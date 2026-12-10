# Built-in course knowledge base

This is an original, concise paraphrase of manufacturing and assembly design knowledge used in course-style DFMA projects. It is a decision aid, not a copy of any lecture or answer file.

## Core DFMA reasoning

1. Preserve product function, required motion, critical interfaces, and specified dimensions before optimising anything else.
2. Ask whether a component must remain independent because it moves relative to another component, needs a different material or process, must be replaced, or must be assembled separately. Otherwise consider integration.
3. Locate before fastening. A lead-in helps a part enter, a locating feature constrains its final position, and the fastener provides clamping. Do not claim a screw is a locating feature unless the geometry actually constrains the part.
4. Prefer one-direction insertion, visible and reachable fasteners, common tools, fewer re-grips, and a stable support sequence.
5. Make service removal explicit. State which fasteners are removed, which are loosened, what retains the part, and where the part exits.
6. Explain every change through a before/after operation. A visually cleaner model is not automatically easier to manufacture or assemble.

## Injection moulding

- Keep nominal walls as uniform as the function permits and transition gradually where thickness changes.
- Add draft in the selected pull direction and check both core and cavity sides.
- Identify undercuts before proposing a fix. A window, split, lifter, or side action changes the tooling problem and must be checked against sealing and stiffness.
- Avoid heavy bosses and ribs attached directly to a cosmetic wall. Core out thick regions and use ribs or gradual transitions when stiffness is needed.
- Keep snap-fit engagement, flex-arm thickness, clearance, and locking face coordinated. A clearance change that removes the locking face is not a successful redesign.
- Use shallow markings and readable radii where the process and function allow them.

## Sheet metal

- Use a feasible inside bend radius and account for material thickness and bend sequence.
- Add bend relief where adjacent flanges would otherwise tear, overlap, or trap material.
- Keep holes and slots clear of bend zones and provide tool access for joining.
- Distinguish a flat-pattern check from a manufacturing guarantee. The former verifies the CAD transformation, not the supplier's complete process window.

## Casting

- Choose a parting direction and parting surface that allow pattern withdrawal.
- Use draft on faces parallel to the withdrawal direction and use cores with supported prints for internal cavities.
- Treat thick junctions as potential late-solidifying regions. Use gradual transitions and a justified feeding or riser strategy.
- Separate as-cast geometry from machining allowance. Functional bores, datums, and sealing faces may need post-cast machining.

## Machining

- Define datums and setups before claiming that a feature is easy to machine.
- Check tool approach, drill depth, internal corner radius, clamping access, and whether a standard tool can reach the feature.
- Reduce avoidable setups and reorientations while preserving functional tolerances.

## Evidence and report language

- A measured dimension supports a dimensional claim.
- A rebuild supports model consistency, not strength or manufacturability.
- A static interference check supports only the tested pose or pose set.
- A drag or motion check supports only the tested range and configuration.
- A Pack and Go reopen supports reference completeness.
- A STEP round trip supports interchange geometry and placement, not the native feature tree.

Use the four report questions for every change: original problem, DFM/DFA analysis, modification, and reason for improvement. State remaining limits instead of converting assumptions into guarantees.
