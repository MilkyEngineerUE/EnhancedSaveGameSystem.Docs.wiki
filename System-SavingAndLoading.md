# Introduction

Saving and loading is easy in the plugin and is managed through the [`SaveGameSubsystem`](SaveGameSubsystem). For example, quick save can be implemented in a player controller like so:  
	![Quick Save and Load](img/quick_save_load.png)

# Slots

## Types

### Save

### Checkpoint

### Auto Save

# Rotational Save Slots

# Under the Hood

What does the plugin do under the hood? The following sections describe its behavior [on save](#on-save) and [on load](#on-load).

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

If the actor implements the [`SaveGameObject`](SaveGameObject) interface:

<blockquote>

Run the actor's [`OnPreSerializeSaveGame`](SaveGameObject#OnPreSerializeSaveGame) event

Serialize the actor's:

- Path
- Transform
- If the actor was spawned:
	- GUID
	- Class
- "SaveGame" marked properties
- Event graph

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
- Event graph

Run the actor's [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame) event
</blockquote>
</blockquote>

Call the `SaveGameSubsystem`'s [`OnPostSaveGameOperation`](SaveGameSubsystem#OnPreSaveGameOperation) event

</blockquote>