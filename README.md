![DFMA CAD Expert. Can a round cutter make this pocket? SolidWorks views show the same part before and after four inside corners are rounded.](assets/examples/pocket-cover.png)

**DFMA CAD Expert** gives your AI manufacturing and assembly design guidance. Ask about a feature in chat, or connect SolidWorks to edit a working copy and get the model, measurements and illustrated report back.

**[📥 Try the original part](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/before.SLDPRT)**　·　**[📄 Open the sample report](examples/pocket/pocket-review.pdf)**　·　**[🚀 Install the skill](#install)**

## 💬 Can I cut the pocket as drawn?

> **You**　“I have a Ø10 mm end mill. Can it reach those corners?”<br>
> **Agent**　“It fits between the walls, but its 5 mm radius leaves stock in a sharp corner. Does a square insert need to fit?”<br>
> **You**　“It’s a clearance recess. We can leave material in the corners.”

![Cutter detail in plan. A round cutter leaves stock at a sharp corner. At an R8 wall its centre can follow an R3 arc.](assets/examples/cutter-in-corner.svg)

**Decision**　Use R8 on the four vertical corners. With this cutter, the centre can follow a **3 mm arc** around each one. A square insert would call for a different fit check.

## 🛠️ Make the edit in SolidWorks

Download the original part above and give your agent this prompt.

```text
Open before.SLDPRT and work on a copy.
Keep the pocket opening 60 × 40 mm and the depth 8 mm.
Round the four vertical inside edges to R8 and rebuild.
Return the editable part, a STEP export and a one-page illustrated review.
```

| 📐 What we checked in the STEP files | Original | Revised |
| --- | ---: | ---: |
| Opening between straight walls | 60 × 40 mm | 60 × 40 mm |
| Depth from top face to floor | 8 mm | 8 mm |
| Vertical pocket corners | Sharp | 4 × R8 |
| Solid bodies | 1 | 1 |

[🔍 Inspect the SolidWorks top view](assets/examples/pocket-plan.png) · [Read the measurement record](examples/pocket/checks.json)

## 📦 What comes back

[![Actual one-page review of the clearance pocket. Click to open the PDF.](assets/examples/pocket-report.png)](examples/pocket/pocket-review.pdf)

| Download | What you can do with it |
| --- | --- |
| 🧩 [`after.SLDPRT`](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.SLDPRT) | Open the revised feature tree in SolidWorks 2025. |
| ↗️ [`after.step`](https://github.com/IAMFanxy13/dfma-cad-expert/releases/download/pocket-demo-1/after.step) | Inspect the revised solid in another CAD system. |
| 📝 [`pocket-review.pdf`](examples/pocket/pocket-review.pdf) | See the marked-up edit, cutter calculation and dimensions on one page. |

The two parts were rebuilt and exported in SolidWorks 2025. The dimensions above come from reading back both STEP files. Feeds, cutting loads and the programmed toolpath belong to the CAM setup.

## 🧰 Explore other design questions

<details>
<summary><strong>📐 Machining · 🧩 Assembly · ⚙️ Motion and service</strong></summary>

- **A square insert has to fit.** Inspect mating corners, datums, tolerances, stock and tool access. Compare clearance changes against the locating faces.
- **The plate mounts inside a machine.** Inspect components, mates and fasteners. Look for parts to combine, features that locate before tightening and room for a driver. Show installation and removal order in a labelled exploded view.
- **A linkage passes close to the plate.** Check motion and interference at specified poses or across the tested range. Capture the critical section or insertion path.

</details>

<details>
<summary><strong>📄 Sheet metal · 🧴 Injection moulding · 🏭 Casting</strong></summary>

- **Fold the recess from sheet.** Review bend radii, reliefs, holes, joining and flange access. Compare folded corners with the flat pattern.
- **Mould the recess.** Review pull direction, draft, undercuts, wall thickness, ribs, bosses, sink risk and snap clearances.
- **Cast a blank for finish machining.** Check parting, core support, feeding and hot spots. Mark the machining allowance on the surfaces that need finishing.

</details>

<details>
<summary><strong>📸 Visual reports · 🗂️ Project records · 📦 Assembly delivery</strong></summary>

- **Review a project.** Inspect features, sketches, configurations, bodies and critical interfaces. [Prepare a case folder](dfma-cad-expert/scripts/prepare_case.py), preserve the originals and checkpoint edits.
- **Explain a change.** Request a PDF or editable PowerPoint with matching views, detail sections, assembly arrows, design trade-offs and measured checks.
- **Hand over an assembly.** Collect dependencies with Pack and Go, reopen the relocated package, check references and deliver a file manifest, change log and outstanding warnings.
- **Apply local requirements.** [Index optional private references](dfma-cad-expert/scripts/index_course_pack.py) and cite verified pages in the report. A [public-file checker](dfma-cad-expert/scripts/check_public_payload.py) helps screen material before sharing a fork.

</details>

## Install

Copy the [`dfma-cad-expert` folder](dfma-cad-expert) into `~/.codex/skills/` and open a new Codex chat. Q&A uses the [included manufacturing notes](dfma-cad-expert/references/course-knowledge-base.md). To edit files, give your agent access to SolidWorks through a working COM, MCP or desktop automation connection.

[Example downloads](https://github.com/IAMFanxy13/dfma-cad-expert/releases/tag/pocket-demo-1) · [CAD verification guide](dfma-cad-expert/references/cad-evidence.md) · [MIT license](LICENSE)
