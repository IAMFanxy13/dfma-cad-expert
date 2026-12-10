# DFMA CAD Expert

**Can a Ø10 mm end mill cut this pocket?**

![Two SolidWorks views of the same pocket. The original has square internal corners. The revised pocket has four R8 corners.](assets/examples/pocket-comparison.png)

The cutter fits between the walls. The trouble starts when it reaches a corner. A Ø10 mm end mill leaves at least a 5 mm inside radius, even if its centre follows the walls as closely as possible. The left-hand drawing calls for a sharp corner.

### What would you change?

This pocket is a clearance recess. Its straight walls must stay 60 × 40 mm apart and its floor must stay 8 mm deep. The brief allows material to remain in the corners. That last detail matters. A square-ended insert that needs the whole footprint would change the answer.

In SolidWorks we selected the **four vertical edges inside the pocket** and gave them an **8 mm fillet**. The edge where the floor meets each straight wall stays square in section. In plan view the cutter centre can now follow a **3 mm arc** around each corner (8 mm part radius minus 5 mm tool radius).

| Check on the example part | Original | Revised |
| --- | --- | --- |
| Pocket opening, straight wall to straight wall | 60 × 40 mm | 60 × 40 mm |
| Depth below the top face | 8 mm | 8 mm |
| Inside corners viewed from above | Four sharp intersections | Four R8 cylindrical faces |

Both parts were rebuilt and exported from SolidWorks 2025. The revised STEP contains all four R8 surfaces. The tool-centre arc is a geometry calculation. Cutting loads, feeds and toolpaths would need a CAM setup. [See the top view](assets/examples/pocket-plan.png).

### Try the same workflow

Install the [skill folder](dfma-cad-expert) in your agent’s skills directory. For Codex on a personal machine, use `~/.codex/skills/dfma-cad-expert/`.

**Ask a question**

“My pocket has sharp internal corners. I have a 10 mm end mill. What should I check before rounding them?”

**Give it a model**

“Open my pocket part in SolidWorks. Keep the wall spacing and floor depth. Round the four inside corners in a copy and return the edited part, a STEP file and a short report showing what you measured.”

The skill includes its own [manufacturing and assembly notes](dfma-cad-expert/references/course-knowledge-base.md). You can ask about machining, sheet metal, casting, injection moulding or assembly without supplying a reference library. To edit a model, your agent needs access to SolidWorks through a working automation connection on the CAD machine.

[Skill instructions](dfma-cad-expert/SKILL.md) · [CAD checks](dfma-cad-expert/references/cad-evidence.md) · [License](LICENSE)
