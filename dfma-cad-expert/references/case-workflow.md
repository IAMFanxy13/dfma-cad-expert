# Case workflow

Use this checklist when the user asks for a full design review or redesign.

## 1. Build the case record

Create an isolated working directory. Record:

- task title, deadline, required deliverables, and file-naming rules;
- source files that were actually available;
- immutable interfaces, required motion, material or process assumptions;
- known dimensions and dimensions that still need measurement;
- the rubric rows that the proposed work must answer.

Do not copy private course documents into the public skill repository.

## 2. Inspect before deciding

Open the native model or a safe copy. Map the feature tree and assembly tree to physical functions. For each suspected problem, capture the component name, feature or face, view, measurement method, and confidence.

Separate four labels in notes:

- **Fact** — directly measured or visible in the supplied model.
- **Course rule** — supported by a supplied lecture, lab, solution, or rubric.
- **Judgement** — engineering interpretation of the fact and rule.
- **Assumption** — needed to continue but not supplied by the brief.

## 3. Select changes

Rank candidate changes by rubric impact, preservation of function, verification cost, and risk to the native model. Choose the smallest set that answers the brief. A change is ready to implement only when its affected interfaces, dependent features, and acceptance check are known.

Examples of useful acceptance checks:

- a holder seats against the datum face before screws are tightened;
- a regulator nut resists rotation while the screw is turned from the accessible side;
- a guard has a defined release screw and a clear exit path;
- a snap-fit has a measured engagement clearance and a plausible mould pull direction;
- a casting core has two supported prints and the thick region has an explicitly limited feed path.

## 4. Implement with checkpoints

Save a pre-change copy. Make one related change group at a time. Rebuild, inspect the tree, and save a new checkpoint. If a change creates a new error or cannot be verified, restore the working copy to the last known-good checkpoint and document the reason.

## 5. Close the evidence loop

Reopen the saved native file. Run the checks that the claim requires. Capture matching before and after views. Update the report only after the evidence is available. Finish with a submission manifest containing filenames, file types, reopen status, and known limitations.
