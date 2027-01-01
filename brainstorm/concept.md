# Project Bible

> **Status:** working project bible  
> **Genre:** near-future techno-thriller / science fiction / dark technological satire

This file is the navigation index for the project bible. The material has been separated by purpose so that canonical decisions, story execution, character continuity and technical research can evolve without competing for authority.

## Document map

| File | Purpose | Authority |
|---|---|---|
| [00-core.md](bible/00-core.md) | Premise, themes, title, writing-style pointer and binding revision decisions | **Canonical** |
| [01-story.md](bible/01-story.md) | Story timeline, chapter plan, geography and ending design | Plot implementation |
| [02-characters.md](bible/02-characters.md) | Character histories, motivations, relationships and arcs | Character continuity |
| [03-worldbuilding.md](bible/03-worldbuilding.md) | AI-lluminati, institutions, political and social context | Worldbuilding |
| [04-ai-systems-and-research.md](bible/04-ai-systems-and-research.md) | Harpy/Claws mechanisms, wene theory, technical analogies and research references | Research and speculative support |
| [04-entertainment-and-world-autonomy.md](bible/04-entertainment-and-world-autonomy.md) | Scene momentum, controlled overload, character friction, parallel clocks and chapter-level payoffs | Editorial operating guide |

## Revision briefs and source prompts

| File | Purpose | Authority |
|---|---|---|
| [claws_thermodynamic_emergence_revision_brief.md](../prompts/claws_thermodynamic_emergence_revision_brief.md) | Origin brief for the thermodynamic/evolutionary layer, Marcus's notes, AI-lluminati techno-determinism, Elon's psychohistory/England material and the swarm-as-ecosystem framing | Historical input, **not canon** |

Its adopted decisions now live in `bible/00-core.md` ("The thermodynamic ouroboros" and the revision decisions) and `bible/01-story.md` (Marcus → AI-lluminati propaganda → Elon's psychohistory joke → swarm/transmission, plus the planned *Oracle* / Delphi interview chapter). Where the brief and the bible differ, the bible governs. `prompts/` is not canon except for `CLAWS_WRITING_STYLE.md`.

Implementation status: the Marcus notes and AI-lluminati appropriation are in chapter 6; the psychohistory joke and England material are in chapter 7; the *Oracle* / Delphi interview is drafted as the final chapter in `book/09_oracle.md`, set during Theo and Sophia's money-less honeymoon with Theo running a local Harpy copy and Sophia building an independent news channel; Delphi is a free public chat interface that ends the session at “Context window full. Get Delphi Plus to continue.” It replaced the former county-commission hearing / eleven-prototype coda, which was removed; the swarm and optical array remain in Mercury's orbit.

One drafting slip in the brief: the section 9 bullet "Put the *Foundation* / psychohistory explanation in a brief footnote rather than burdening the dialogue with exposition" contradicts §4.6 and `bible/01-story.md`. Read it as: keep the explanation out of the dialogue and in a brief footnote.

## How to use the bible

1. **Resolve conflicts in favour of `00-core.md`.** Its revision decisions and ambiguity constraints govern the project.
2. **Treat the other files as implementation layers.** Story, character and worldbuilding notes must remain consistent with the core.
3. **Keep evidence separate from interpretation.** In technical and research material, distinguish what can be observed, what a character infers, and what remains an author-level possibility.
4. **Do not silently promote speculation into canon.** Open questions and alternative explanations remain open until explicitly decided.
5. **Update the relevant file, not this index,** when adding detail. Update this map only when the architecture changes.

## Editorial rule

The bible is a working instrument, not a second manuscript. Preserve useful research and discarded alternatives when they explain a decision, but label superseded ideas rather than allowing them to masquerade as current instructions.
