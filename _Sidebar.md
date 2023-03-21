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
<summary>Serialization</summary>
<blockquote>

- [Defining Serialization: Saving and Loading](System-Serialization#defining-serialization--saving-and-loading)
- [Serialization Workflow](System-Serialization#serialization-workflow)
	- [On Save](System-Serialization#on-save)
	- [On Load](System-Serialization#on-load)
- [Actor Serialization](System-Serialization#actor-serialization)
	- [Assigning the SaveGameObject Interface](System-Serialization#assigning-the-savegameobject-interface)
	- [Serializing Properties](System-Serialization#serializing-properties)
	- [Event Graph Serialization](System-Serialization#event-graph-serialization)
	- [Serialization in OnSerializeSaveGame](System-Serialization#serialization-in-onserializesavegame)
- [This `OnSerializeSaveGame` event is called on serialization, meaning that it is called **both** when saving and loading a save game archive. This means that any node called within `OnSerializeSaveGame` that has an `Archive` parameter (of type `SaveGameArchive`), will be context sensitive and be reading from the archive on load, and writing to the archive on save. So when serializing, this means we only have to define what gets serialized *once*, instead of implementing separate `OnLoad` and `OnSave` events. This reduces the possibility of developer error, because you only serialize a property **once** instead of having to add individual read and write property nodes to the `OnLoad` and `OnSave` events.](System-Serialization#this--onserializesavegame--event-is-called-on-serialization--meaning-that-it-is-called---both---when-saving-and-loading-a-save-game-archive--this-means-that-any-node-called-within--onserializesavegame--that-has-an--archive--parameter--of-type--savegamearchive----will-be-context-sensitive-and-be-reading-from-the-archive-on-load--and-writing-to-the-archive-on-save--so-when-serializing--this-means-we-only-have-to-define-what-gets-serialized--once---instead-of-implementing-separate--onload--and--onsave--events--this-reduces-the-possibility-of-developer-error--because-you-only-serialize-a-property---once---instead-of-having-to-add-individual-read-and-write-property-nodes-to-the--onload--and--onsave--events-)
- [](System-Serialization#)
- [For example, the [`SerializeItem`](SaveGameFunctionLibrary#SerializeItem) node takes a property and writes it to the archive (if saving) or loads the saved value from the archive into the property (if loading). As you can see, we only need a single serialize node for each property, instead of two nodes (a save/write and a load/read).](System-Serialization#for-example--the---serializeitem---savegamefunctionlibrary-serializeitem--node-takes-a-property-and-writes-it-to-the-archive--if-saving--or-loads-the-saved-value-from-the-archive-into-the-property--if-loading---as-you-can-see--we-only-need-a-single-serialize-node-for-each-property--instead-of-two-nodes--a-save-write-and-a-load-read--)
	- [Spawned versus Level Placed Actors](System-Serialization#spawned-versus-level-placed-actors)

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
	- [Example](SaveGameFunctionLibrary#example-1)
- [SerializeObjectInstance](SaveGameFunctionLibrary#serializeobjectinstance)
	- [Example](SaveGameFunctionLibrary#example-2)
- [CustomVersion](SaveGameFunctionLibrary#customversion)
	- [Recommendations](SaveGameFunctionLibrary#recommendations)
	- [Example](SaveGameFunctionLibrary#example-3)
- [CustomVersionSequence](SaveGameFunctionLibrary#customversionsequence)
	- [Example](SaveGameFunctionLibrary#example-4)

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
- [![OnSerializeSaveGame Multiple Serialize](./img/onserializesavegame_multiple_example.png)](SaveGameObject#--onserializesavegame-multiple-serialize----img-onserializesavegame_multiple_example-png-)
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
