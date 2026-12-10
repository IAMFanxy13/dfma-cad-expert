# DFMA CAD Expert

> 💬 **You** · “I have a Ø10 mm end mill. Can I cut this pocket as drawn?”

![Original SolidWorks pocket with a sharp inside corner beside the revised part with an R8 corner.](assets/examples/pocket-comparison.png)

| 📥 You supply | 🛠️ The agent edits | 📦 You receive |
| --- | --- | --- |
| [`before.SLDPRT`](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/before.SLDPRT) + the features to preserve | Four inside corners in a working copy | [Editable part](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.SLDPRT) · [STEP](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.step) · [PDF review](examples/pocket/pocket-review.pdf) |

Follow this example conversation or download the original part and try the prompts yourself. The files and measurements come from a SolidWorks 2025 run.

### 💬 1 · Ask an engineering question

**Agent** · “The cutter fits between the walls. Where two walls meet, its 5 mm radius leaves material in the corner. Does a square insert need to sit there?”

**You** · “It’s a clearance recess. The corners can keep some material.”

![Plan detail. A round cutter leaves material at a sharp corner. Along an R8 wall its centre follows an R3 arc.](assets/examples/cutter-in-corner.svg)

**Agent** · “Then R8 works for this example. Subtract the cutter’s 5 mm radius from the wall’s 8 mm radius and its centre has a 3 mm arc to follow.”

### 📂 2 · Hand over the model and brief

**You** · “Open `before.SLDPRT`. Keep the opening 60 × 40 mm and the floor 8 mm deep. Show me which edges you would change.”

**Agent** · “The four vertical edges where the pocket walls meet. Rounding the edges around the floor would change a different surface.”

With your own part, give the agent a local file path. It can inspect features, sketches, dimensions, bodies and configurations. Include any required interfaces or acceptance criteria in the brief. The skill supplies the [manufacturing knowledge](dfma-cad-expert/references/course-knowledge-base.md).

### 🛠️ 3 · Make the edit and check the saved geometry

**You** · “Go ahead in a copy. Send me the editable part and a STEP that I can open in another CAD system.”

| 🧩 **SolidWorks edit** | 📏 **STEP readback** |
| --- | --- |
| [![Top view of the revised pocket showing the four inside fillets](assets/examples/pocket-plan.png)](assets/examples/pocket-plan.png) | Both exports contain **one solid**. The opening measures **60 × 40 mm** and the depth **8 mm** in each. The revised export contains **four cylindrical faces of radius 8 mm**. |
| [Open the revised feature tree · SLDPRT](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.SLDPRT) | [Download the exchange geometry · STEP](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.step) |

### 📝 4 · Ask for a report you can hand to the shop

**You** · “Write a one-page review. Circle the changed corner, explain why the cutter fits and show what you measured.”

[![One-page report. The upper half compares SolidWorks views. Below, the cutter calculation sits beside the three STEP checks.](assets/examples/pocket-report.png)](examples/pocket/pocket-review.pdf)

**Agent** · “The PDF shows the original corner, the R8 edit and the dimensions from the STEP files. The R3 tool-centre arc is calculated. Cutting loads and feeds still need a CAM setup.”

[📄 Read the report](examples/pocket/pocket-review.pdf) · [🔎 Inspect the measurement record](examples/pocket/checks.json) · [📦 Get all four example files](https://github.com/IAMFanxy13/dfma-cad-expert/releases/tag/pocket-demo-1)

### 🔀 Where the same conversation can go next

These are follow-up prompts for a different brief or a larger assembly. Give the agent the corresponding model to run the checks.

| Ask about this part in a new context | What to ask the agent to inspect or deliver |
| --- | --- |
| 📐 “A square insert now fits inside. What must change?” | Inspect the mating corners, datums, tolerances, stock and cutter access. Compare ways to clear the insert while preserving its locating faces. |
| 🧩 “How does this plate go into the machine?” | Trace components, mates and fasteners. Identify opportunities to combine fixed parts, locate before tightening, and reach each screw. Show assembly order and removal direction on a labelled exploded view. |
| ⚙️ “Does the linkage clear it as it turns?” | Inspect relative motion, tool access and interference at identified poses or over the tested range. Capture the critical section or path. |
| 📄 “Could we fold a tray from sheet instead?” | Review bend radii, reliefs, flange access, holes and weld locations. Inspect the flat pattern and folded corners. |
| 🧴 “What if this recess is injection-moulded?” | Mark the pull direction and inspect draft, undercuts, wall thickness, ribs, bosses, sink-risk junctions and snap clearances. |
| 🏭 “What would the cast blank look like?” | Check parting and draft, core support, hot spots and feeding. Mark machining allowance on the surfaces that need finishing. |
| 📦 “Send the complete machine to a colleague.” | Checkpoint the working assembly, rebuild, collect references with Pack and Go, reopen the relocated package and list resolved components and outstanding warnings. |
| 🖼️ “I need an editable design review.” | Request PowerPoint or PDF with an overview, before/after views, dimensioned details, sections and assembly arrows. Ask for the change log, check results and file manifest. |

### 🚀 Run it on your project

Install the [skill folder](dfma-cad-expert) in `~/.codex/skills/` and open a new Codex chat. Q&A uses the included notes. For file edits, connect your agent to SolidWorks through COM, MCP or desktop automation. Available checks depend on that connection.

<details>
<summary>🗂️ Project setup, private references and publishing tools</summary>

- [Prepare a case folder](dfma-cad-expert/scripts/prepare_case.py) for originals, working copies, screenshots, reports and handover files.
- [Index optional local references](dfma-cad-expert/scripts/index_course_pack.py) when a project has its own specifications or rubric. Use verified pages to explain project-specific decisions.
- [Check public files](dfma-cad-expert/scripts/check_public_payload.py) for likely private paths, identifiers or CAD attachments before sharing a fork.

</details>

[Skill instructions](dfma-cad-expert/SKILL.md) · [CAD verification guide](dfma-cad-expert/references/cad-evidence.md) · [License](LICENSE)
