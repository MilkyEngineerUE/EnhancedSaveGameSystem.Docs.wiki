# Defining Serialization: Saving and Loading

Serialization is the method of writing into or reading from a linear archive of data. This means that the terms "saving and loading" are methods of serialization. Thus, in this documentation, we use the term "serialization" as a blanket term to define the process of saving (writing) or loading (reading) save game data.

# Actor Serialization

Serializing actors is simple in the plugin. As soon as you assign the [`SaveGameObject`](SaveGameObject) interface to an actor, the plugin will automatically detect it, and serialize it. If an actor doesn't have this interface, it won't get serialized.

## Assigning the SaveGameObject Interface

1. Open (or create) the actor you'd like to save
2. Click on "Class Settings" in the toolbar at the top
2. In the "Class Settings" panel on the right add the [`SaveGameObject`](SaveGameObject) interface:  
	![Implement SaveGameObject Interface](./img/implement_interface.png)

By implementing the [`SaveGameObject`](SaveGameObject) interface, your actor will now be included in save games. It will be spawned on load (if necessary), stay destroyed (if level placed), and serialize its transform (location, rotation, and scale).

If that actor is to be spawned, it can optionally implement the [`SetGUID`](SaveGameObject#SetGUID) and [`GetGUID`](SaveGameObject#GetGUID) interface methods. You can read about this in the [Spawned versus Level Placed Actors](#spawned-versus-level-placed-actors) section.

## Serializing Properties

Once the [`SaveGameObject`](SaveGameObject) interface has been implemented on an actor, it is now ready to be serialized. The easiest way to serialize the state of an actor is through "SaveGame" marked properties. You can serialize a properties like so:
1. Select the property in the variables section of the "My Blueprint" panel
2. In the details panel, go to the "Advanced" category
3. Enable the "SaveGame" specifier  
	!["SaveGame" Specifier](./img/savegame_specifier.png)

Once this is done, the "SaveGame" marked properties will automatically be serialized. If you're needing to do any post-serialize step on those properties, you can do this by implementing [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame), or pre-serialize step with [`OnPreSerializeSaveGame`](SaveGameObject#OnPreSerializeSaveGame).

## Serialization in OnSerializeSaveGame

When needing to serialize properties that can't be marked "SaveGame" or when wanting to conditionally serialize properties to reduce the size of your save games, one would implement the `SaveGameObject` interface's [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame) event. This event provides a reference to an `Archive` parameter, which is the save game archive that is being saved to or loaded from, and the `Is Loading` parameter, which indicates whether or not we're saving to or loading from the archive.  
	![OnSerializeSaveGame](./img/onserializesavegame.png)

This `OnSerializeSaveGame` event is called on serialization, meaning that it is called **both** when saving and loading a save game archive. This means that any node called within `OnSerializeSaveGame` that has an `Archive` parameter (of type `SaveGameArchive`), will be context sensitive and be reading from the archive on load, and writing to the archive on save. So when serializing, this means we only have to define what gets serialized *once*, instead of implementing separate `OnLoad` and `OnSave` events. This reduces the possibility of developer error, because you only serialize a property **once** instead of having to add individual read and write property nodes to the `OnLoad` and `OnSave` events.
 
For example, the [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) node takes a property and writes it to the archive (if saving) or loads the saved value from the archive into the property (if loading). As you can see, we only need a single serialize node for each property, instead of two nodes (a save/write and a load/read).

![OnSerializeSaveGame Multiple Serialize](./img/onserializesavegame_multiple.png)  
**Note**: The `LastHitBone` and `LastHitLocation` variables could instead be marked "SaveGame", but are being used like above for explanation.

`OnSerializeSaveGame` is also perfect for serializing properties that *can't* be marked "SaveGame". For example, actor attachments are handled by components through the `AttachParent` and `AttachSocketName` properties, which are engine variables that we can't modify. So we can store our attach parent actor and socket into local variables *on save*, serialize them both (only save if we have a valid `AttachParent`), and then when we're loading, reattach the actor to our saved `AttachSocket` on the `AttachParent`.

![OnSerializeSaveGame Multiple Serialize](./img/onserializesavegame_multiple_example.png)
**Note**: [`SerializeSequence`](SaveGameFunctionLibrary#SerializeSequence) is a useful node for common patterns in `OnSerializeSaveGame`. Additionally, read up about conditional serialization in the [`SerializeItem`](SaveGameFunctionLibrary#example-1) examples.

It should be noted that properties serialized in `OnSerializeSaveGame` are stored with a position in the archive. This means a number of things:
1. Properties serialized in archives are orderless. If you rearrange Serialize nodes (like [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) and [`SerializeObjectInstance`](SaveGameFunctionLibrary#SerializeObjectInstance)), they'll still load the properties in older save games (no need to version)
2. Properties can be conditionally serialized by using the convenience `Save` parameter in Serialize methods (see the example in [`SerializeItem`](SaveGameFunctionLibrary#conditional-serialization)). Serialize functions will return false if a property can't be loaded or found in the archive

Additionally, `OnSerializeSaveGame` is also used as the "Post Save/Load Game" event, this means that it is executed after all of the "SaveGame" marked properties have been serialized, and is useful for any post serialization work.

## Spawned versus Level Placed Actors

In the plugin, spawned and level-placed actors behave slightly differently to each other on spawn and actor destruction. They otherwise are serialized in exactly the same way. Let's take a look at their slight differences.

### Level Placed Actors

Save game actors that have been placed in (and cooked into) the level, don't individually save any extra data, nor do they have any real considerations. However, if they are destroyed, the save game keeps reference of its destruction, and when the level has been reloaded, will forcibly destroy that actor.

### Spawned Actors

When a save game actor has been spawned and then saved, the save game system will store the following extra data for you:
- Its class
- Its Globally Unique Identifier (GUID, retrieved from the implementation of [`GetGUID`](SaveGameObject#GetGUID))

When the save game has been loaded, it will then load the actor's GUID, and if the GUID is valid, check to see if there are *any* other save game actors that are already spawned and share that same GUID. If there is such an actor, it will forego spawning a new one, and serialize the save game data into that actor instead. If the GUID is *not* valid, a new actor will be spawned from the loaded class, and then serialize the save game data into that spawned actor.

This GUID is hence a useful way to ensure that no duplicate actors are spawned, and *should* be used when a duplicate of a spawned actor is about to be spawned. A good example of this, is the player's character, which is spawned by the game mode on a Player Start (by default), and then possessed by the player controller. By assigning a GUID to that character (a GUID that is shared between the Game Mode character and the save game character), the save game system will grab that already spawned character with the matching GUID, and then serialize the save game properties into it.

If a spawned actor has been destroyed, it doesn't get saved out at all; so there's no need to handle anything here.
