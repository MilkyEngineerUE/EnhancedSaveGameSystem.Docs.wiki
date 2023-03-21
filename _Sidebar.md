<details>
<summary>Home</summary>
<blockquote>

- [Introduction](Home#introduction)
- [Plugin Features](Home#plugin-features)
- [Planned Features](Home#planned-features)
- [Example Project](Home#example-project)

</blockquote>
</details>
<details>
<summary>Quick Start</summary>
<blockquote>

- [Install the Plugin](Quick-Start#install-the-plugin)
- [Enable the Plugin](Quick-Start#enable-the-plugin)
- [Quick Save and Load](Quick-Start#quick-save-and-load)
- [Serialize our Character](Quick-Start#serialize-our-character)
- [Serializing Actors](Quick-Start#serializing-actors)
	- [Actor GUIDs](Quick-Start#actor-guids)
	- [OnSerializeSaveGame](Quick-Start#onserializesavegame)

</blockquote>
</details>

**System**
<blockquote>

<details>
<summary>Saving and Loading</summary>
<blockquote>

- [Introduction](System-SavingAndLoading#introduction)
- [Slots](System-SavingAndLoading#slots)
	- [Types](System-SavingAndLoading#types)
		- [Save](System-SavingAndLoading#save)
		- [Checkpoint](System-SavingAndLoading#checkpoint)
		- [Auto Save](System-SavingAndLoading#auto-save)
- [Rotational Save Slots](System-SavingAndLoading#rotational-save-slots)
- [Under the Hood](System-SavingAndLoading#under-the-hood)
	- [On Save](System-SavingAndLoading#on-save)
	- [On Load](System-SavingAndLoading#on-load)

</blockquote>
</details>
<details>
<summary>Serialization</summary>
<blockquote>

- [Defining Serialization: Saving and Loading](System-Serialization#defining-serialization--saving-and-loading)
- [Actor Serialization](System-Serialization#actor-serialization)
	- [Assigning the SaveGameObject Interface](System-Serialization#assigning-the-savegameobject-interface)
	- [Serializing Properties](System-Serialization#serializing-properties)
	- [Serialization in OnSerializeSaveGame](System-Serialization#serialization-in-onserializesavegame)
	- [Spawned versus Level Placed Actors](System-Serialization#spawned-versus-level-placed-actors)
		- [Level Placed Actors](System-Serialization#level-placed-actors)
		- [Spawned Actors](System-Serialization#spawned-actors)

</blockquote>
</details>
<details>
<summary>Level Streaming</summary>
<blockquote>

- [Preventing Levels from being Serialized](System-LevelStreaming#preventing-levels-from-being-serialized)

</blockquote>
</details>

</blockquote>

**API Reference**
<blockquote>

<details>
<summary>SaveGameFunctionLibrary</summary>
<blockquote>

- [SerializeSequence](SaveGameFunctionLibrary#serializesequence)
	- [Example](SaveGameFunctionLibrary#example)
- [SerializeItem](SaveGameFunctionLibrary#serializeitem)
	- [Examples](SaveGameFunctionLibrary#examples)
		- [Serialize Unmodifiable Variables](SaveGameFunctionLibrary#serialize-unmodifiable-variables)
		- [Conditional Serialization](SaveGameFunctionLibrary#conditional-serialization)
- [SerializeObjectInstance](SaveGameFunctionLibrary#serializeobjectinstance)
	- [Example](SaveGameFunctionLibrary#example-1)
- [CustomVersion](SaveGameFunctionLibrary#customversion)
	- [Recommendations](SaveGameFunctionLibrary#recommendations)
	- [Example](SaveGameFunctionLibrary#example-2)
- [CustomVersionSequence](SaveGameFunctionLibrary#customversionsequence)
	- [Example](SaveGameFunctionLibrary#example-3)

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

- [OnPreSerializeSaveGame](SaveGameObject#onpreserializesavegame)
- [OnSerializeSaveGame](SaveGameObject#onserializesavegame)
	- [Example](SaveGameObject#example)
- [GetTransientDependencies](SaveGameObject#gettransientdependencies)
- [SetGUID](SaveGameObject#setguid)
- [GetGUID](SaveGameObject#getguid)

</blockquote>
</details>
<details>
<summary>SaveGameSubsystem</summary>
<blockquote>

- [SaveGame](SaveGameSubsystem#savegame)
- [LoadMostRecentGame](SaveGameSubsystem#loadmostrecentgame)
- [OnPreSaveGameOperation](SaveGameSubsystem#onpresavegameoperation)
- [OnPostSaveGameOperation](SaveGameSubsystem#onpostsavegameoperation)

</blockquote>
</details>

</blockquote>
