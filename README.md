<div align="center">

<img src="./assets/hero.svg" alt="DFMA CAD Expert — from design question to verified CAD" width="100%" />

# DFMA CAD Expert

### From a design question to a verified CAD deliverable

<p>
  A course-grounded AI skill for manufacturing, assembly, SolidWorks review, CAD optimisation, and evidence-based reporting.
</p>

<p>
  <a href="./dfma-cad-expert/SKILL.md"><img src="https://img.shields.io/badge/Codex-Skill-243447?style=for-the-badge" alt="Codex Skill" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge" alt="MIT License" /></a>
</p>

</div>

## ✨ The idea

General AI can discuss almost anything. This skill gives it a focused engineering way of thinking for DFMA and CAD work. It carries an original, paraphrased manufacturing knowledge base and turns every recommendation into an evidence chain.

> **brief requirement → CAD fact → manufacturing principle → change → verification → report**

You provide the task and the CAD path. You do not need to attach a lecture pack for the skill to work.

<div align="center">

### 💬 Ask&nbsp;&nbsp;→&nbsp;&nbsp;🛠️ Build&nbsp;&nbsp;→&nbsp;&nbsp;✅ Prove&nbsp;&nbsp;→&nbsp;&nbsp;📦 Deliver

</div>

| You give it | It does | You get back |
| --- | --- | --- |
| A design brief and a SolidWorks or STEP path | Reads the model, applies the built-in DFMA knowledge, changes an isolated copy, and verifies the stated requirements | An improved CAD package, evidence images, and a report that explains every change |

## 🧠 Two modes

| Ask for a professional answer | Ask for an engineered deliverable |
| --- | --- |
| Explain a defect, fit, process, assembly step, or report decision. | Inspect, optimise, verify, and package a SolidWorks project. |
| Get a clear distinction between fact, judgement, assumption, and evidence. | Receive a working CAD copy, report, screenshots, checks, and a submission manifest. |

<img src="./assets/dual-mode.svg" alt="Ask, build, verify, deliver" width="100%" />

### 🎬 A tiny synthetic example

Imagine a user gives the skill a small assembly and asks, “make this easier to assemble and service.” The skill turns the vague request into visible engineering decisions:

<table>
<tr>
<td width="33%" align="center"><img src="./assets/examples/locating-before-fastening.svg" alt="Locating before fastening" width="100%" /><br /><b>📍 Locate before fastening</b></td>
<td width="33%" align="center"><img src="./assets/examples/nut-keeper-single-side.svg" alt="Single-side nut retention" width="100%" /><br /><b>🔒 Prevent rotation</b></td>
<td width="33%" align="center"><img src="./assets/examples/service-cover-exit.svg" alt="Service cover exit path" width="100%" /><br /><b>🧰 Show the exit path</b></td>
</tr>
</table>

The point is not the specific geometry. The point is the method: **show the original operation, show the changed interface, then show the evidence that the new operation works.**

### 🧪 A real SolidWorks smoke test

The workflow has also been run end-to-end on a small synthetic SolidWorks part. The problem is deliberately classic and obvious: **an oversized blank carries 120 mm of length when the design only needs 80 mm**. The skill edits the native driving dimension, rather than replacing the model with a picture:

| Stage | Native CAD evidence |
| --- | --- |
| 🔴 Before | `120 × 80 × 20 mm` block; extra blank length is visible in the isometric view |
| 🟢 Change | Driving dimension updated from `120 mm` to `80 mm` in the isolated working copy |
| ✅ Verify | SolidWorks rebuild succeeded; native file saved; non-blank front/top/right/isometric previews generated |
| 📦 Deliver | STEP exported and re-imported into a new native part; one solid body and `128,000 mm³` volume recovered |

This is a **smoke test of the automation contract**, not a claim that one toy block represents every engineering problem. Real projects still need a brief-specific diagnosis, interface checks, and human review of the evidence.

➡️ Full run record: [`examples/solidworks-smoke-test.md`](./examples/solidworks-smoke-test.md)

#### 📸 Real SolidWorks-generated views

<table>
<tr>
<td width="50%" align="center"><img src="./assets/examples/solidworks-before.png" alt="SolidWorks before view" width="100%" /><br /><b>🔴 Before · 120 mm blank</b></td>
<td width="50%" align="center"><img src="./assets/examples/solidworks-after.png" alt="SolidWorks after view" width="100%" /><br /><b>🟢 After · 80 mm blank</b></td>
</tr>
</table>

These are exported from the actual SolidWorks run, not generated illustrations. The matching front views are also kept in the repository for evidence review.

## 🧰 What it knows

The built-in knowledge layer covers the decisions that repeatedly matter in manufacturing and assembly design:

<table>
<tr><td>Injection moulding</td><td>wall thickness, draft, pull direction, undercuts, core/cavity access, ribs, bosses, sink-risk junctions, snap-fit clearance</td></tr>
<tr><td>Sheet metal</td><td>bend radius, bend relief, hole clearance, flange access, joining, weld access, flat-pattern sanity</td></tr>
<tr><td>Casting</td><td>parting direction, draft, cores, core prints, hot spots, feeding strategy, machining allowance</td></tr>
<tr><td>Machining</td><td>datums, setups, tool access, standard stock, internal radii, drill access, secondary operations</td></tr>
<tr><td>Assembly and service</td><td>part count, locating before fastening, lead-ins, tool access, one-direction insertion, motion, maintenance</td></tr>
</table>

## 🔄 How the CAD mode works

```mermaid
flowchart LR
    A[Task brief + CAD path] --> B[Read-only inspection]
    B --> C[Course-grounded diagnosis]
    C --> D[Change plan + acceptance checks]
    D --> E[Pack and Go work copy]
    E --> F[SolidWorks mutation]
    F --> G[Rebuild + measure + verify]
    G --> H[Evidence images + report]
    H --> I[Native package / STEP / PDF]
```

The skill preserves the supplied model, saves checkpoints, serialises CAD operations, reopens the result, and narrows its conclusion to the checks that were actually completed.

## 📦 What comes out

- Optimised native SolidWorks parts or assemblies in an isolated work folder
- Pack and Go archive with resolved references
- STEP export and round-trip check when requested
- PDF or PPTX report with before/after SolidWorks views
- Overview, close-up, section, exploded, and path images when the claim needs them
- Change log, verification record, and final file manifest

## 📝 Report language that holds up

Every change is explained through four questions:

| Original problem | DFM / DFA analysis | Modification | Reason for improvement |
| --- | --- | --- | --- |
| Where is the issue? | Which principle explains it? | What changed in CAD? | Which operation improved, and what proves it? |

The skill does not turn a rebuild into a strength claim, a single pose into full-travel clearance, or a STEP round trip into a native feature-tree guarantee.

## 🚀 Quick start

Install the `dfma-cad-expert` folder into the skills directory used by your Codex setup. Then ask for a review or an implementation using a real CAD path:

```text
Review project-folder/assembly.SLDASM using DFMA principles.
Keep the source untouched. If the change is justified, create a Pack and Go copy,
optimise the model, verify the relevant interfaces, and return the CAD package and PDF report.
```

Create an isolated case folder when you need one:

```powershell
python .\dfma-cad-expert\scripts\prepare_case.py assignment-01 --root .\cases
```

## 🖥️ CAD runtime

Question answering works with the skill alone. Actual CAD mutation requires SolidWorks plus a usable COM, MCP, or desktop automation bridge in the target environment. The skill detects that boundary and gives an explicit manual path when automation is unavailable.

## 🔒 Private course material

The public repository contains original workflow and paraphrased knowledge only. It does not contain instructor slides, assignment PDFs, answer models, private links, student submissions, or CAD files. A personal installation may point `DFMA_COURSE_PACK` to a local course directory for additional evidence. That directory remains outside this repository.

## 🗂️ Repository layout

```text
dfma-cad-expert/
├─ dfma-cad-expert/
│  ├─ SKILL.md
│  ├─ agents/openai.yaml
│  ├─ references/
│  └─ scripts/
├─ assets/hero.svg
├─ assets/dual-mode.svg
├─ assets/examples/
├─ README.md
├─ LICENSE
└─ .gitignore
```

Before publishing a fork, run the public-content check:

```powershell
python .\dfma-cad-expert\scripts\check_public_payload.py .
```

## 📄 License

MIT for the original workflow and scripts in this repository. Third-party software, course materials, CAD files, and screenshots remain governed by their own licenses and permissions.
