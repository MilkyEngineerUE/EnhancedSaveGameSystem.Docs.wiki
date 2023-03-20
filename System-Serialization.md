# Defining Serialization: Saving and Loading

Serialization is the method of writing into or reading from a linear archive of data. This means that the terms "saving and loading" are methods of serialization. Thus, in this documentation, we use the term serialization as a blanket term to define the process of saving (writing) or loading (reading) save game data.

# Serialization Workflow

## On Save

When a user saves their game, the plugin will automatically do the following (**Async** prefix means multi-threaded):
<blockquote>

Call the `SaveGameSubystem`'s [`OnPreSaveGameOperation`](SaveGameSubystem#OnPreSaveGameOperation) event

For each level in the world:

<blockquote>

If the level is able to be serialized ([see here](System-LevelStreaming#Preventing-Levels-from-Being-Serialized)):

<blockquote>

For each actor in that level:
	
<blockquote>

If the actor implements the [`SaveGameObject` interface](SaveGameObject):

<blockquote>

Run the actor's [`OnPreSerializeSaveGame` ](SaveGameObject#OnPreSerializeSaveGame) event

Serialize the actor's:

- Path
- Transform
- If the actor was spawned:
	- GUID
	- Class
- "SaveGame" marked properties
- Event graph ([see here](#event-graph-serialization))

Run the actor's [`OnSerializeSaveGame` ](SaveGameObject#OnSerializeSaveGame) event

</blockquote>
</blockquote>

**Async:** Order the level actors [based on their dependencies](TODO).

**Async:** Compress the level's save game (and versioning) data as a level archive

</blockquote>
</blockquote>

**Async:** Merge each level's archive data into a single world archive

**Async:** Store the world archive using the engine's [`ISaveGameSystem::SaveGame`](https://docs.unrealengine.com/API/Runtime/Engine/ISaveGameSystem/SaveGame/) method

Call the `SaveGameSubsystem`'s [`OnPostSaveGameOperation`](SaveGameSubystem#OnPreSaveGameOperation) event
</blockquote>

## On Load

When loading a save game, the plugin will (**Async** prefix means multi-threaded):

<blockquote>

Call the `SaveGameSubystem`'s [`OnPreSaveGameOperation`](SaveGameSubystem#OnPreSaveGameOperation) event

**Async:** Restore the merged save game archive using the engine's [`ISaveGameSystem::LoadGame`](https://docs.unrealengine.com/API/Runtime/Engine/ISaveGameSystem/LoadGame/) method

**Async:** For each level archive in the world archive:

<blockquote>

**Async:** Decompress the level archive

For each actor in that level archive:

<blockquote>

Run the actor's [`OnPreSerializeSaveGame` ](SaveGameObject#OnPreSerializeSaveGame) event

Serialize the actor's:

- Path
- Transform
- If the actor needs to be spawned:
	- GUID
	- Class (and then spawn that actor into the real level)
- "SaveGame" marked properties
- Event graph ([see here](#event-graph-serialization))

Run the actor's [`OnSerializeSaveGame` ](SaveGameObject#OnSerializeSaveGame) event
</blockquote>
</blockquote>

Call the `SaveGameSubsystem`'s [`OnPostSaveGameOperation`](SaveGameSubystem#OnPreSaveGameOperation) event

</blockquote>

# Actor Serialization

Serializing actors is simple in the plugin. As soon as you assign the [`SaveGameObject` interface](SaveGameObject) to an actor, the plugin will automatically detect it, and serialize it.

## Assigning the SaveGameObject Interface

## Serializing Properties

## Event Graph Serialization

## Conditional Serialization

This means that henever you see a node that has the serialize name in it, and has a parameter input named "Archive" (like the image below), that the node is context sensitive, and can either read (when loading) from the save game archive, or write (on save) to it (note the "pass by reference" diamonds on the input pins). The benefit of this approach is that you don't need separate nodes for read and write, and thus not need to duplicate 

![SerializeItem](./img/serializeitem.png)