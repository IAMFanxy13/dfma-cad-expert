# CAD evidence guide

This reference keeps CAD claims proportional to the check that was actually run.

## Native SolidWorks inspection

Use the FeatureManager and ConfigurationManager to inspect the model. Record feature names as shown by SolidWorks. Check sketches and driving dimensions before editing downstream features. For assemblies, inspect component paths, mate references, suppression state, configurations, and fixed or floating status.

Useful evidence types include:

| Claim | Evidence that supports it |
| --- | --- |
| A feature exists | Feature tree entry plus a matching view or section |
| A dimension is preserved | Measured value in the saved working model |
| A part can be inserted | Exploded or path view with component identity and direction |
| A part can be removed for service | Release sequence and a clear exit path |
| Static clearance exists | Interference or clearance check at named poses |
| Motion is preserved | Native assembly drag or motion check over the stated range |
| A mould or casting direction is plausible | Draft or section analysis tied to the stated pull direction |
| A flat pattern is plausible | Successful unfold or flat-pattern check with the relevant reliefs |
| STEP is usable | Export, re-import, body/component count, and placement check |

Do not use a screenshot of a final pose as evidence of an insertion path. Do not use a successful rebuild as evidence of strength, fatigue life, sealing, mould filling, or full-travel clearance.

## Safe automation pattern

When a SolidWorks connector or COM bridge is available, keep the sequence serialized:

1. identify the active document and configuration;
2. save or copy to the isolated case workspace;
3. read and record state;
4. perform one mutation or one measurement group;
5. rebuild and collect errors and warnings;
6. save a checkpoint;
7. close and reopen before the final export.

If an API call fails, record the error and switch to a manual click path after one diagnosed retry. Do not repeatedly issue unknown commands against the source document.

## STEP boundary

STEP preserves interchange geometry and placement. It generally does not preserve the native feature tree, driving sketches, mates, or design intent. Treat a successful round trip as interchange evidence only.
