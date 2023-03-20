# Introduction

Under the hood, Unreal Engine has a built-in [save game system](https://docs.unrealengine.com/InteractiveExperiences/SaveGame/) that is very basic. It allows users to make a save game object that can be populated with data which can then be saved out. However, marshalling all of this data to one monolithic object is cumbersome, error-prone, and hard to extend.

This is where the *Enhanced Save Game System* (ESGS) plugin shines. By assigning the [SaveGameObject](SaveGameObject) interface to actors, the system will automatically save and load data for every save game actor in the game world.

# Plugin Features

ESGS has the following features:
- Compressed save game data for smaller save games (compresses asynchronously on a separate thread)
- Easily:
	- serialize modifiable properties by marking them "SaveGame"
	- serialize unmodifiable properties using the [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) method (e.g., non-SaveGame engine properties)
	- conditionally serialize properties, reducing the size of save games
- Supports **any** serializable property type (including all container types and user-defined structures)
- Serialize object instances like sub-objects and components using [`SerializeObjectInstance`](SaveGameFunctionLibrary#SerializeObjectInstance)
- Easy versioning via project defined enums
	- Versioning nodes keep reference to enum and validate for issues
	- Easily migrate old save game data to newer versions of your game
	- Convenience functions that manage ordered migrations
- Automatically restores state of streamed in and out actors when level streaming
- Dependency-based ordered loading of actors
	- Ensures an actor is loaded *after* an actor it references
	- Useful for attachments to other save game actors
- Persists actor destruction of level-added save game actors
	- If a non-spawned save game actor is destroyed, it will stay destroyed on load
- Supports save games for all the engine supported platforms
	- ESGS is built upon the built-in Save Game System, thus any platforms Epic supports, this plugin will support
	- Currently tested on Android, Windows, OS X, and PlayStation. But theoretically will work on any platform.
- Supports auto-saving at regular intervals
- Rotating save game slots for redundancy
	- Each time the user saves, it will save to a new slot until the configurable limit is met. Once the limit is met, it will slowly overwrite the oldest slots
	- Rotates individually for each save game type (Manual, AutoSave, Checkpoint, etc.)
	- If a save game can't load, will load the previous redundant slot
- [Global save game objects](SaveGameGlobalObject) that persist between worlds (e.g., store character loadouts, keep track of collectibles, etc)

# Planned Features
- Save game slot metadata (i.e., thumbnails, descriptions, etc.)
- Multithreaded Actor Serialization

# Example Project

An example project built upon the FPS template with save game integration, 

- [Save Game Example](https://github.com/MilkyEngineerUE/SaveGameExample)