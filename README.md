# MFE205 DFMA Expert

> A course-grounded workflow for turning CAD evidence into defensible manufacturing and assembly decisions.

[![Skill format](https://img.shields.io/badge/Codex-skill-243447)](./mfe205-dfma-expert/SKILL.md)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-2ea44f)](./LICENSE)

## What this skill does

General-purpose AI can explain many engineering topics, but it may not follow the knowledge and marking logic of one manufacturing course consistently. This skill carries its own original, paraphrased MFE205 knowledge base and supplies that missing workflow.

Give it a task brief and CAD model in the active workspace. You do not need to attach the lectures. It helps the AI:

1. identify the actual design or assembly problem;
2. connect the problem to the supplied course principle;
3. inspect or automate SolidWorks checks when the environment supports them;
4. make the smallest justified change in an isolated copy;
5. verify the changed geometry and state exactly what the evidence proves;
6. build a clear four-part explanation for the final report.

The four report questions are:

| Original problem | DFM / DFA analysis | Modification | Reason for improvement |
| --- | --- | --- | --- |
| Where is the problem? | Why does the course say it matters? | What actually changed? | What became easier, and how was it checked? |

## CAD automation with guardrails

The skill can use an available SolidWorks connector, COM bridge, or explicit manual click path. It reads first, works in a Pack and Go copy, saves checkpoints, serializes operations, and reopens the saved model before final delivery. It does not claim full motion, strength, mould release, or manufacturability from a single screenshot or rebuild result.

Automation is optional. The design reasoning and evidence discipline still work when CAD automation is unavailable.

## Why course materials stay private

The repository contains an original workflow, checklists, and scripts. It does not contain instructor slides, assignment PDFs, official answer models, private Learning Mall links, student submissions, or copied course text. During a private case, the user can provide those materials locally, and the skill uses them as evidence without bundling them into this repository.

## Private course-pack mode

For a personal Codex setup, you may point `MFE205_COURSE_PACK` at a local directory containing the course downloads. The skill already works without that directory. The private pack only adds local evidence, examples, and rubric details for that installation. The directory and its generated index must stay outside this public repository.

Create an inventory when the directory changes:

```powershell
python .\mfe205-dfma-expert\scripts\index_course_pack.py `
  '.\private-course-pack' `
  --output '.\private-course-pack-index.json'
```

The inventory stores filenames, categories, sizes, and hashes. It does not copy or publish the course content.

## Layout

```text
mfe205-dfma-expert-skill/
├─ mfe205-dfma-expert/
│  ├─ SKILL.md
│  ├─ agents/openai.yaml
│  ├─ references/
│  └─ scripts/
├─ README.md
├─ LICENSE
└─ .gitignore
```

## Use it in Codex

Copy the `mfe205-dfma-expert` folder into the skills directory used by your Codex setup, or point your environment at this repository. Then provide the task brief and the local course/CAD files for the current case.

For a new isolated case:

```powershell
python .\mfe205-dfma-expert\scripts\prepare_case.py assignment-01 --root .\cases
```

Before publishing a fork:

```powershell
python .\mfe205-dfma-expert\scripts\check_public_payload.py .
```

## License

MIT for the original workflow and scripts in this repository. Third-party software, course materials, CAD files, and screenshots remain governed by their own licenses and permissions.
