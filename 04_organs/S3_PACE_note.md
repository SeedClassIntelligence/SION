# This is not a distinct organ

Per the confirmed source blueprint, there is **no separate "PACE" organ**.
The Persona System is exactly two components: PersonaSwarm and Auto
Persona Constructor (see `scia_isolated/core_architecture/persona_swarm/CLAUDE.md`).
Code in this folder should be reconciled into that organ, specifically
into whichever of the two components it actually performs — persona
retrieval/construction/scoring belongs to Auto Persona Constructor, not
a third, independent organ.
