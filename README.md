# DFMA CAD Expert

A skill for asking manufacturing questions and editing CAD in SolidWorks. Try it on this part.

> 💬 **“I have a Ø10 end mill. Can you make this pocket with it?”**

![SolidWorks before and after. The same inside corner is circled on both parts. The sharp corner becomes an R8 fillet.](assets/examples/pocket-comparison.png)

| 📥 Start with | 🛠️ Edit in SolidWorks | 📦 Hand over |
| --- | --- | --- |
| [Original pocket · SLDPRT](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/before.SLDPRT) | [Four R8 corners · SLDPRT](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.SLDPRT) | [STEP model](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.step) · [Illustrated PDF](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/pocket-review.pdf) |

## 💬 Ask why the corner matters

A Ø10 cutter fits across the pocket. At the corner, its **5 mm radius** leaves a sliver of stock. Whether that matters depends on what goes inside. A square insert needs that space. This clearance recess can keep the extra material.

![Plan detail showing a round cutter leaving material at a sharp corner and following a 3 mm centreline radius along an R8 wall.](assets/examples/cutter-in-corner.svg)

## 🛠️ Give the agent the file

> 📂 “Open `before.SLDPRT`. Keep the **60 × 40 mm opening** and **8 mm depth**. Round the inside corners in a copy, then give me the editable part, a STEP file and a one-page review.”

The SolidWorks edit selects the **four vertical edges**. An R8 fillet on each leaves a **3 mm tool-centre arc** around the corner. The straight walls and floor retain their positions.

| 🔎 Inspect the geometry | 📝 Read the handover |
| --- | --- |
| [![SolidWorks top view of four rounded pocket corners](assets/examples/pocket-plan.png)](assets/examples/pocket-plan.png) | [![Preview of the actual one-page machining review](assets/examples/pocket-report.png)](examples/pocket/pocket-review.pdf) |
| STEP readback found **one solid in each export**, the same opening and depth, and **four R8 faces** in the revision. | The PDF places the original problem, cutter geometry, SolidWorks edit and measured result on one page. |

## 🧰 What else can I ask about this part?

| If the brief changes… | What the skill can help you do |
| --- | --- |
| 📐 **Machine it to a fit** | Inspect features, sketches, dimensions and datums. Check cutter access, stock, setups and the mating part’s corner clearance. |
| 🧩 **Put it in an assembly** | Inspect mates and references. Compare part count, locating, fastening, tool access and removal order. Check interference and motion at specified poses. |
| 📄 **Fold it from sheet** | Review bend radius, reliefs, hole spacing and joining. Inspect the flat pattern where the model supports unfolding. |
| 🧴 **Injection-mould it** | Examine wall thickness, ribs, bosses, pull direction, draft and undercuts. Mark risk areas on a section. |
| 🏭 **Cast the recess** | Review parting direction, cores, hot spots, feeding and machining allowance. Explain which faces will be finished later. |

<details>
<summary>📦 Files, drawings of the assembly sequence and checks you can request</summary>

- **Native CAD** — edit a working copy, save checkpoints, rebuild and reopen. For assemblies, collect referenced parts with Pack and Go and check the relocated package.
- **Exchange geometry** — export STEP, open it again and check solid count, placement and critical dimensions.
- **Visual report** — request PDF or editable PowerPoint with matched views, labelled details, sections, exploded views or insertion paths as the job requires.
- **Handover record** — list changed features, measurements, warnings, checks and delivered files.

</details>

## 🚀 Try it with your own model

Install the [skill folder](dfma-cad-expert) under `~/.codex/skills/` and start a new chat. Ask a question using its [built-in engineering notes](dfma-cad-expert/references/course-knowledge-base.md), or give the agent your CAD path and the features it must preserve. Model edits require SolidWorks and a connected CAD automation interface.

[📥 Download the example files](https://github.com/IAMFanxy13/dfma-cad-expert/releases/tag/pocket-demo-1) · [📏 Verification guide](dfma-cad-expert/references/cad-evidence.md) · [📚 Optional private references](dfma-cad-expert/references/course-pack-ingestion.md) · [License](LICENSE)
