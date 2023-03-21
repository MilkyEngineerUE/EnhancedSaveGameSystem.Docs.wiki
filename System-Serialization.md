# Defining Serialization: Saving and Loading

Serialization is the method of writing into or reading from a linear archive of data. This means that the terms "saving and loading" are methods of serialization. Thus, in this documentation, we use the term "serialization" as a blanket term to define the process of saving (writing) or loading (reading) save game data.

# Serialization Workflow

## On Save

When a user saves their game, the plugin will automatically do the following (**Async** prefix means multi-threaded):
<blockquote>

Call the `SaveGameSubsystem`'s [`OnPreSaveGameOperation`](SaveGameSubsystem#OnPreSaveGameOperation) event

For each level in the world:

<blockquote>

If the level is able to be serialized ([see here](System-LevelStreaming#Preventing-Levels-from-Being-Serialized)):

<blockquote>

For each actor in that level:
	
<blockquote>

If the actor implements the [`SaveGameObject` interface](SaveGameObject):

<blockquote>

Run the actor's [`OnPreSerializeSaveGame`](SaveGameObject#OnPreSerializeSaveGame) event

Serialize the actor's:

- Path
- Transform
- If the actor was spawned:
	- GUID
	- Class
- "SaveGame" marked properties
- Event graph ([see here](#event-graph-serialization))

Run the actor's [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame) event

</blockquote>
</blockquote>

**Async:** Order the level actors in the level archive [based on their dependencies](TODO).

**Async:** Compress the level's save game (and versioning) data as a level archive

</blockquote>
</blockquote>

**Async:** Merge each level's archive data into a single world archive

**Async:** Store the world archive using the engine's [`ISaveGameSystem::SaveGame`](https://docs.unrealengine.com/API/Runtime/Engine/ISaveGameSystem/SaveGame/) method

Call the `SaveGameSubsystem`'s [`OnPostSaveGameOperation`](SaveGameSubsystem#OnPreSaveGameOperation) event
</blockquote>

## On Load

When loading a save game, the plugin will (**Async** prefix means multi-threaded):

<blockquote>

Call the `SaveGameSubsystem`'s [`OnPreSaveGameOperation`](SaveGameSubsystem#OnPreSaveGameOperation) event

**Async:** Restore the world archive using the engine's [`ISaveGameSystem::LoadGame`](https://docs.unrealengine.com/API/Runtime/Engine/ISaveGameSystem/LoadGame/) method

**Async:** For each level archive in the world archive:

<blockquote>

**Async:** Decompress the level archive

For each actor in that level archive:

<blockquote>

Run the actor's [`OnPreSerializeSaveGame`](SaveGameObject#OnPreSerializeSaveGame) event

Serialize the actor's:

- Path
- Transform
- If the actor needs to be spawned:
	- GUID
	- Class (and then spawn that actor into the real level)
- "SaveGame" marked properties
- Event graph ([see here](#event-graph-serialization))

Run the actor's [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame) event
</blockquote>
</blockquote>

Call the `SaveGameSubsystem`'s [`OnPostSaveGameOperation`](SaveGameSubsystem#OnPreSaveGameOperation) event

</blockquote>

# Actor Serialization

Serializing actors is simple in the plugin. As soon as you assign the [`SaveGameObject` interface](SaveGameObject) to an actor, the plugin will automatically detect it, and serialize it.

## Assigning the SaveGameObject Interface

1. Open (or create) the actor you'd like to save
2. Click on "Class Settings" in the toolbar at the top
2. In the "Class Settings" panel on the right add the [`SaveGameObject` interface](SaveGameObject):  
	![Implement SaveGameObject Interface](./img/implement_interface.png)

By assigning the [`SaveGameObject` interface](SaveGameObject), your actor will now be included in save games. It will be spawned on load (if necessary, see [Spawned versus Level Placed Actors](#spawned-versus-level-placed-actors)), stay destroyed (if level placed), and serialize its transform (location, rotation, and scale).

## Serializing Properties

## Event Graph Serialization

## Serialization in OnSerializeSaveGame

When needing to serialize properties that can't be marked "SaveGame" or when wanting to conditionally serialize properties to reduce the size of your save games, one would implement the `SaveGameObject` interface's [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame) event. This event provides a reference to an `Archive` parameter, which is the save game archive that is being saved to or loaded from, and the `Is Loading` parameter, which indicates whether or not we're saving to or loading from the archive.  
	![OnSerializeSaveGame](./img/onserializesavegame.png)

 This `OnSerializeSaveGame` event is called on serialization, meaning that it is called **both** when saving and loading a save game archive. This means that any node called within `OnSerializeSaveGame` that has an `Archive` parameter (of type `SaveGameArchive`), will be context sensitive and be reading from the archive on load, and writing to the archive on save. So when serializing, this means we only have to define what gets serialized *once*, instead of implementing separate `OnLoad` and `OnSave` events. This reduces the possibility of developer error, because you only serialize a property **once** instead of having to add individual read and write property nodes to the `OnLoad` and `OnSave` events.
 
 For example, the [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) node takes a property and writes it to the archive (if saving) or loads the saved value from the archive into the property (if loading). As you can see, we only need a single serialize node for each property, instead of two nodes (a save/write and a load/read).

![OnSerializeSaveGame Multiple Serialize](./img/onserializesavegame_multiple.png)  
**Note**: The `LastHitBone` and `LastHitLocation` variables could instead be marked "SaveGame", but are being used like above for explanation.

`OnSerializeSaveGame` is also perfect for serializing properties that *can't* be marked "SaveGame". For example, actor attachments are handled by components, and the `AttachParent` and `AttachSocketName` properties are engine variables that we can't modify. So we can store our attach parent actor and socket into local variables *on save*, serialize them both (only save if we have a valid `AttachParent`), and then when we're loading, reattach the actor to our saved `AttachSocket` on the `AttachParent`.

![OnSerializeSaveGame Multiple Serialize](./img/onserializesavegame_multiple_example.png)
**Note**: [`SerializeSequence`](SaveGameFunctionLibrary#SerializeSequence) is a useful node for common patterns in `OnSerializeSaveGame`. Additionally, read up about conditional serialization in the [`SerializeItem`](SaveGameFunctionLibrary#example-1) examples.

It should be noted that properties serialized in `OnSerializeSaveGame` are stored with a position in the archive. This means a number of things:
1. Properties serialized in archives are orderless. If you rearrange Serialize nodes (like [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) and [`SerializeObjectInstance`](SaveGameFunctionLibrary#SerializeObjectInstance)), they'll still load the properties in older save games (no need to version)
2. Properties can be conditionally serialized by using the convenience `Save` parameter in Serialize methods (see the examples in [`SerializeItem`](SaveGameFunctionLibrary#example-1)). Serialize functions will return false if a property can't be loaded or found in the archive

Additionally, `OnSerializeSaveGame` is also used as the "Post Save/Load Game" event, this means that it is executed after all of the "SaveGame" marked properties have been serialized, and is useful for any post serialization work.

## Spawned versus Level Placed Actors
