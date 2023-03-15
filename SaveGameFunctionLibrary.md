# SerializeItem

Will serialize (read if loading or write if saving) the value using the name of the property that contains the value.  
	![SerializeItem](./img/serializeitem.png)

| Parameter			| Description	|
| :---				| :---			|
| Archive (ref)		| The archive to read/write the value from/to (contains a structured archive that must only be used in this context) |
| Value (ref)		| The property that needs to be serialized; if saving, value will be read from this property, if loading, value will be written to this property |
| Override Name		| If filled, will be used as the property name instead of the one automatically obtained by the provided property. Useful for deprecation. |
| **Return Value**	| Returns true if this item was serialized |

## Example

In this example, we're unable use the "SaveGame" specifier to easily serialize the mesh component's velocity. So instead, we're serializing a local variable (using `SerializeItem`) that is used as a proxy for the velocity of our mesh component.  
	![Serialize Velocity](./img/serializeitem_example_velocity.png)

`SerializeItem` can also be conditionally saved. For example, 

# CustomVersion

Will serialize a version into the archive using the specified unique Key. When loading, will return the saved version for that Key. Use this to migrate old save data to your new data layout in newer versions.  
	![CustomVersion](./img/customversion.png)

| Parameter			| Description	|
| :---				| :---			|
| Archive (ref)		| The archive to read/write the version from/to |
| Key				| A globally unique ID used to store the version against |
| Version			| The version to store for the specified Key |
| FriendlyName		| A name to store for the specified Key. Used for Debug purposes. |
| **Return Value**	| The serialized version value for the specified key. -1 if no version was found. |

## Recommendations

- The preferable way to use the Custom Version node is by using the helper methods that exist when you add a version definition to the ESGS project settings. That way, you can define and keep track of versions in a user-defined enumeration. You can read up more about this in the [Versioning section](Versioning)  
	![CustomVersion with Version Enum](./img/customversion_enum.png)
- If you're using the Custom Version node to just migrate old data, use the [`CustomVersionSequence`](#CustomVersionSequence) node.

## Example

When needing to migrate old save game data to new layouts when loading, use the following pattern:
![CustomVersion with Version Enum How-To](./img/customversion_enum_howto.png)

# CustomVersionSequence

Custom Version Sequence is a convenience node that provides a quick and easy way to migrate old save data to new layouts when loading. The node will only show up if you add a version definition to the ESGS project settings.  
	![CustomVersion Sequence](./img/customversionsequence.png)

It operates exactly the same as the [`CustomVersion`](#CustomVersion) node, though instead of manually adding comparisons for each version you want to check (like in the picture below), it has output pins for each of the versions you want to migrate. You can add/remove pins by right clicking the node, or selecting the checkboxes in the details panel after selecting the node.
	![CustomVersion Sequence Equivalence](./img/customversionsequence_equivalence.png)

## Example

For example, in a previous version of our actor, we were serializing out `AngularVelocity` in degrees, and decided to use radians instead. So we've added a new "Degrees to Radians" version to the *ProjectVersion* enum, added the Custom Version Sequence, and then if the loaded save game is older than the "Degrees to Radians" version, it will start the conversion. Any newer save games will save and load `AngularVelocity` in radians without needing to run the conversion.  
	![CustomVersion Sequence](./img/customversionsequence_example.png)