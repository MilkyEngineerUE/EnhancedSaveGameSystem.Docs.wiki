# Install the Plugin

1. Download the latest version of the plugin for your engine version [from here.](https://github.com/MilkyEngineerUE/EnhancedSaveGameSystem/releases)
2. Unzip to `[ProjectFolder]/Plugins/EnhancedSaveGameSystem/`

# Enable the Plugin

1. In the Unreal Engine window menu, open Edit->Plugins
2. Navigate to the "System" category
3. Enable "Enhanced Save Game System"  
	![Enable Plugin](./img/enable_plugin.png)
4. Restart Editor

# Quick Save and Load

The easiest way to set up saving and loading is by creating a quick save and load input action.

1. Open Project Settings->Input and add action mappings for `QuickSave` and `QuickLoad` (in this case, `F5` and `F6`):  
	![QuickSave and QuickLoad Action Mappings](img/action_mappings.png)
2. Open (or create) your PlayerController Blueprint
3. Add the input actions for `QuickSave` and `QuickLoad` to the PlayerController. From here, access the Save Game Subystem, and call [`SaveGame`](SaveGameSubsystem#SaveGame) and [`LoadMostRecentGame`](SaveGameSubsystem#LoadMostRecentGame).  
	![Quick Save and Load](img/quick_save_load.png)

# Serialize our Character

1. Open (or create) your Character Blueprint
2. Open "Class Settings" and add the [SaveGameObject](SaveGameObject) interface:  
	![Implement SaveGameObject Interface](./img/implement_interface.png)
3. Mark any properties that need to be serialized with the "SaveGame" specifier:
	1. Select the property
	2. Go to the "Advanced" section in the property's details panel
	3. Enable "SaveGame"  
		!["SaveGame" Specifier](./img/savegame_specifier.png)
4. *(optional)* If the player character is spawned (i.e., through the GameMode), we need to assign a Globally Unique Identifier (or GUID).
	1. Make a new variable of type [GUID](https://docs.unrealengine.com/BlueprintAPI/Guid/) called `SaveGUID`:  
		![SaveGUID Variable](./img/saveguid.png)
	2. Generate a value for `SaveGUID`:  
		![Generate GUID for SaveGUID](./img/generate_guid.png)  
		**Note**: This assumes that there will only be one instance of this character actor. If there will be more, assign a [new GUID](https://docs.unrealengine.com/BlueprintAPI/Guid/NewGuid/) at runtime.
	3. Implement the [`SetGUID`](SaveGameObject#SetGUID) and [`GetGUID`](SaveGameObject#GetGUID) interface methods. Ensure that `SetGUID` returns true:  
		![SetGUID Method](./img/setguid.png)  
		![GetGUID Method](./img/getguid.png)
5. Serialize the Control Rotation with the character, so that we're facing the correct orientation on load. Implement the following in the [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame) interface method. Ensure that `ControlRotation` is a local variable:  
	![Serialize Control Rotation](./img/character_onserialize.png)
6. *(optional)* If we want our character to retain their movement and velocity, serialize the movement component's velocity and movement mode by adding the following extensions (in the comment bubbles) to [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame):  
	![Serialize Movement](./img/character_onserialize_extended.png)

# Serializing Actors

In general, steps 1-4 of the [*Serialize our Character*](#Serialize-our-Character) section apply to serialization of any actor.

## Actor GUIDs

GUIDs are the main way that ESGS keeps track of spawned actors: if an actor is spawned, it **needs** to have a GUID assigned and returned by the [`GetGUID`](SaveGameObject#GetGUID) interface method. This is because an actor could be spawned at runtime before ESGS has a chance to spawn and load that actor itself, thus resulting in duplicates of the expected actor. By assigning a GUID, ESGS can load save game data into the existing spawned actor that shares the same GUID as the save game data.

Loaded (non-spawned, level-added) actors are unique already, and thus don't need to be assigned a GUID.

## OnSerializeSaveGame
Additionally, by implementing the [`OnSerializeSaveGame`](SaveGameObject#OnSerializeSaveGame) interface method, developers are able to:
- serialize properties that otherwise can't be marked with the "SaveGame" specifier
- use [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) to serialize variables of *any* type (due to its wildcard nature); and
- conditionally serialize properties using [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) to reduce save game size

For example, this implementation of `OnSerializeSaveGame` below is serializing out velocities whose properties aren't able to be marked "SaveGame", but also *only* serializes out the velocities if they are non-zero, thus reducing the size of the save game:
	![Example OnSerializeSaveGame](./img/actor_onserializesavegame_velocity.png)
