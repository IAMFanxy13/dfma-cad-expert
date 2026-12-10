# Reporting and visual evidence

The report should let a reader understand the design without opening the CAD file.

## Four-column change table

Use one row per meaningful change:

| Original problem | DFM / DFA analysis | Modification | Reason for improvement |
| --- | --- | --- | --- |
| Exact part, feature, or operation | Course principle and consequence | Actual changed geometry or connection | Changed operation, evidence, trade-off, and limit |

Keep each row tied to one verifiable change. Use a short source note such as `Lecture 3, slide 5` only when that page or slide was actually read.

## Image sequence

For each change, use this order when the geometry is difficult to read:

1. overview of the complete assembly with A/B/C labels;
2. matching before and after SolidWorks views;
3. real-part close-up or section with the changed faces and dimensions;
4. exploded view with component names and arrows when assembly order matters;
5. verification view such as a clearance check, path, flat pattern, draft direction, or mating interface.

Use the same camera direction for before and after where possible. Crop whitespace, keep labels away from model edges, and use arrows that terminate on the actual feature. Do not label a comparison-only reference model as the student's modified model.

## Assembly explanations

Write the action sequence in physical order. State which component is supported first, which locating feature engages, which fastener is installed, which side the tool approaches from, and what remains removable for service. If a component is retained by a keeper, lip, pocket, weld, or fastener, show the retaining interface in a close-up section.

## Honest conclusion

End each change with a bounded conclusion. For example, “The saved model was checked at the three listed poses” is precise. “The mechanism is guaranteed not to collide” is not supported unless the full required motion and all relevant conditions were actually checked.
