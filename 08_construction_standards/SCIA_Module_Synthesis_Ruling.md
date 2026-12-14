# SCIA Module Synthesis Ruling — construction doctrine amendment

**Creator:** William Darnell Jernigan IV — Patent USPTO #63/827,977
**Given:** 2026-11-21, in the build conversation; the creator's text follows verbatim (the opening "Exactly. The police officer example proves the point:" refers to an example discussed outside this repository). **Status:** creator ruling; amends how the corrected framework's
Rule 5 ("No invented competence") is applied. It supersedes the builder's earlier reading "do not fill a field unless the source
assets establish it".

---

The framework itself defines what a complete module should contain. The source banks are not the only possible way to populate those fields.
The better distinction is this:
The framework defines the required anatomy of competence.
The source assets provide evidence, specialization, and provenance, but they do not have to literally contain every field.

So Claude Code should be able to look at a competence such as:

```
Police Officer Use-of-Force Judgment
```

and, from the MI framework, know that a competent intelligence module should contain things like:

* what the officer must understand;
* what signals matter;
* what risks matter;
* what evidence matters;
* what judgments must be made;
* what uncertainty exists;
* what failure modes exist;
* what verification is required;
* what outputs the reasoning should produce.

That is not fabrication if those are the necessary functional components of competent reasoning for that bounded capability.
The same is true for MKH. If the module is:

```
Traffic Stop Execution
```

then the MKH framework itself tells us that competent know-how requires:

* preconditions;
* inputs;
* stages;
* procedural steps;
* decision points;
* branches;
* evidence requirements;
* verification;
* failure handling;
* recovery;
* completion criteria.

Claude Code should not need a source sentence saying:
"Stage 1 is approach the vehicle."
before it can construct a workflow if the competence logically requires a workflow and the framework is asking for one.
Where the source banks matter is in grounding and specialization.
So I would separate module content into three classes:

```
1. FRAMEWORK-REQUIRED
What a complete module of this type must contain.

2. COMPETENCE-INFERRED
What must logically exist for this bounded competence to function.

3. SOURCE-GROUNDED
What the expert/methodology banks specifically contribute,
confirm, specialize, constrain, or enrich.
```

The mistake was treating the banks like a database from which every module field had to be literally extracted. They are not.
They are better understood as the intelligence reservoir feeding the module compiler. The framework is the construction blueprint.

For MI, Claude Code should effectively ask:

```
Given this bounded competence,
what must an intelligent system know,
notice,
reason about,
evaluate,
compare,
diagnose,
judge,
question,
verify,
and avoid
in order to perform this thinking competently?
```

Then the 26-section MI anatomy tells it where those answers belong.
For MKH, it should ask:

```
Given this bounded operational competence,
what must a competent operator actually do,
in what order,
under what conditions,
with what inputs,
using what methods,
making what decisions,
checking what evidence,
handling what failures,
and stopping when what conditions are met?
```

Then the 29-section MKH anatomy gives the structure.
The expert and methodology banks then answer questions like:

```
Which experts already embody this competence?
Which methodologies strengthen it?
What specialized reasoning should be added?
What domain-specific heuristics exist?
What methods improve the procedure?
What known approaches overlap or conflict?
```

Claude Code should not be blocked because a persona file never explicitly says "mental model." It can construct a mental model because the MI framework requires one and because it can reason about what mental model is necessary for that competence.
The important safeguard is that Claude should label the origin correctly. For example:

```
mental_model:
  origin_type: COMPETENCE_INFERRED
  basis:
    - MI framework requires mental model
    - competence boundary = capability gap diagnosis
  supporting_sources:
    - persona_669
    - persona_980
    - methodology_XX
```

Whereas a specific expert heuristic might be `origin_type: SOURCE_GROUNDED`, and something purely structural could be `origin_type: FRAMEWORK_REQUIRED`.

The earlier rule changes from "Do not fill a field unless the source assets establish it." to:

**Populate every framework-required component that can be competently constructed from the defined competence itself. Use the source banks to ground, enrich, specialize, constrain, verify, and trace that construction. Leave GAP only when the competence cannot be responsibly specified even after framework-guided reasoning and source enrichment.**

The next pass should therefore be a true module synthesis pass, not another extraction pass: take each discovered competence and actually build the intelligence that belongs inside the framework, using the banks as supporting intelligence, not as a field-by-field limitation.
