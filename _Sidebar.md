<details>
<summary>Home</summary>
<blockquote>

- [Introduction](Home#Introduction)
- [Plugin Features](Home#Plugin-Features)
- [Planned Features](Home#Planned-Features)
- [Example Project](Home#Example-Project)

</blockquote>
</details>
<details>
<summary>Quick Start</summary>
<blockquote>

- [Install the Plugin](Quick-Start#Install-the-Plugin)
- [Enable the Plugin](Quick-Start#Enable-the-Plugin)
- [Quick Save and Load](Quick-Start#Quick-Save-and-Load)
- [Serialize our Character](Quick-Start#Serialize-our-Character)
- [Serializing Actors](Quick-Start#Serializing-Actors)
	- [Actor GUIDs](Quick-Start#Actor-GUIDs)
	- [OnSerializeSaveGame](Quick-Start#OnSerializeSaveGame)

</blockquote>
</details>

**System**
<blockquote>

<details>
<summary>Serialization</summary>
<blockquote>

- [Defining Serialization: Saving and Loading](System-Serialization#Defining-Serialization--Saving-and-Loading)
- [Serialization Workflow](System-Serialization#Serialization-Workflow)
	- [On Save](System-Serialization#On-Save)
	- [On Load](System-Serialization#On-Load)
- [Actor Serialization](System-Serialization#Actor-Serialization)
	- [Assigning the SaveGameObject Interface](System-Serialization#Assigning-the-SaveGameObject-Interface)
	- [Serializing Properties](System-Serialization#Serializing-Properties)
	- [Event Graph Serialization](System-Serialization#Event-Graph-Serialization)
	- [Conditional Serialization](System-Serialization#Conditional-Serialization)

</blockquote>
</details>
<details>
<summary>Level Streaming</summary>
<blockquote>

- [Preventing Levels from Being Serialized](System-LevelStreaming#Preventing-Levels-from-Being-Serialized)

</blockquote>
</details>

</blockquote>

**API Reference**
<blockquote>

<details>
<summary>SaveGameFunctionLibrary</summary>
<blockquote>

- [SerializeSequence](SaveGameFunctionLibrary#SerializeSequence)
	- [Example](SaveGameFunctionLibrary#Example)
- [SerializeItem](SaveGameFunctionLibrary#SerializeItem)
	- [Example](SaveGameFunctionLibrary#Example-1)
- [CustomVersion](SaveGameFunctionLibrary#CustomVersion)
	- [Recommendations](SaveGameFunctionLibrary#Recommendations)
	- [Example](SaveGameFunctionLibrary#Example-2)
- [CustomVersionSequence](SaveGameFunctionLibrary#CustomVersionSequence)
	- [Example](SaveGameFunctionLibrary#Example-3)

</blockquote>
</details>
<details>
<summary>SaveGameGlobalObject</summary>
<blockquote>


</blockquote>
</details>
<details>
<summary>SaveGameObject Interface</summary>
<blockquote>

- [Save Game Object Interface](SaveGameObject#Save-Game-Object-Interface)
	- [SetGUID](SaveGameObject#SetGUID)
	- [GetGUID](SaveGameObject#GetGUID)
	- [OnPreSerializeSaveGame](SaveGameObject#OnPreSerializeSaveGame)
	- [OnSerializeSaveGame](SaveGameObject#OnSerializeSaveGame)
	- [GetTransientDependencies](SaveGameObject#GetTransientDependencies)

</blockquote>
</details>
<details>
<summary>SaveGameSubsystem</summary>
<blockquote>

- [SaveGame](SaveGameSubsystem#SaveGame)
- [LoadMostRecentGame](SaveGameSubsystem#LoadMostRecentGame)
- [OnPreSaveGameOperation](SaveGameSubsystem#OnPreSaveGameOperation)
- [OnPostSaveGameOperation](SaveGameSubsystem#OnPostSaveGameOperation)

</blockquote>
</details>

</blockquote>
