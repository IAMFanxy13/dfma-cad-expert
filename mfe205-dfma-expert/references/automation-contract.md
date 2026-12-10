# CAD automation contract

This skill coordinates an AI with a CAD host. It is not a standalone geometry kernel and cannot replace SolidWorks, a licensed automation bridge, or a user-operated desktop session.

## Adapter capabilities

An adapter may expose some or all of these capabilities:

| Capability | Minimum result to record |
| --- | --- |
| Open and identify | document path, configuration, version, and active state |
| Read model | bodies, features, sketches, dimensions, components, mates, and warnings |
| Measure | value, units, selected entities, and view or method |
| Mutate | operation requested, affected document, and returned status |
| Rebuild | error count, warning count, and feature state |
| Verify | check type, pose or direction, selected objects, and result |
| Save and package | checkpoint path, Pack and Go contents, and reopen result |

Do not infer a capability from the adapter name. Test the smallest read-only call first.

## Mutation gate

Before a mutation, state the proposed feature, affected part, preserved interfaces, acceptance check, and output location. User approval may be conversational or already included in an explicit implementation request. The skill must still preserve the supplied source and use a new working copy.

## Evidence contract

Every completed mutation should leave:

- a saved native working file;
- a short change record with the original issue and course principle;
- at least one before/after view or measured comparison;
- rebuild status after the change;
- checks matched to the claim, such as interference, insertion path, draft, flat pattern, or relative motion;
- a final submission manifest and reopen status.

If any item is missing, narrow the final claim. “Geometry was edited” and “the design is fully validated” are different statements.

## Packaging contract

For native SolidWorks delivery, use Pack and Go or an equivalent reference-preserving package. Reopen the package from a clean location and confirm that the top-level assembly resolves every required component. For STEP delivery, export and re-import it, then record body or component count and placement. Do not assume that a STEP file contains a native feature tree or mates.
