# Claws of the Harpy — Consolidated Revision Plan

**Status:** Canonical. This file supersedes `brainstorm/claws_harpy_revision_plan.md` and
`brainstorm/watcher_twist.md` (v9). The earlier `brainstorm/side_channel.md` variant is also
superseded; its partial-Source Marcus and three-column taxonomy are not canon.

**Prepared:** 2026-11-14, against commit `59cb241`.

**Implementation status (2026-11-14):** Phases 1–3 are applied. §3.3 (the post-deletion beat) is
deferred pending the §5 ending decision. The build completed; the pre-implementation state in §0.2
is retained for traceability.

**Implementation status (2026-12-03):** §5 Option B is now applied. The ouroboros/thesis coda in
`book/08_recipe.md` has been replaced by the concrete county-hearing sequence, the post-deletion
model beat, and the final array image. §3.3 is no longer deferred.

**Scope:** The structural “Side-Channel” rewrite, the remaining behavioral-inheritance work, the
continuity reconciliation the two source plans missed, canon sync, validation, and build.

**Source hierarchy:** `brainstorm/concept.md` > current `book/*.md` > `brainstorm/critique.md` >
`brainstorm/recipe_notes.md` > other design notes. Where this plan conflicts with the bible, the
bible wins and the conflict is called out below.

---

## 0. Orientation

### 0.1 Chapter numbering

`build_ebook.py` enumerates the files in `CHAPTER_SEQUENCE` starting at 1, so `00_intro.md`
consumes chapter 1. Source files do not contain `{#chapter-N}`; the builder injects it into the
first heading line.

| File | Built chapter | Notes |
|---|---:|---|
| `book/00_intro.md` | 1 | Dedication + disclaimer; first heading is `# Disclaimer`. |
| `book/01_ouroboros.md` | 2 | Sophia’s apartment pass. |
| `book/02_harpy.md` | 3 | Sophia’s apartment + Source exchange. |
| `book/03_preprint.md` | 4 | No changes. |
| `book/04_claws.md` | 5 | Marcus denial seed. |
| `book/05_help.md` | 6 | Structural rewrite; retitle `Side-Channel`. |
| `book/06_justine.md` | 7 | Two-column paragraph + pitch softening. |
| `book/07_elon.md` | 8 | Selection edits + footnote `[^6]`. |
| `book/08_recipe.md` | 9 | Marcus line + conditional post-deletion beat. |
| `book/09_note.md` | 10 | Appended after the sequence; no changes. |

**Use file paths and quoted anchors, not chapter numbers.** The older plans mislabel several
locations: the two-column paragraph and the “too perfect” paragraph live in `book/06_justine.md`
(built 7), not `book/05_help.md` (built 6).

### 0.2 Current state (verified)

- The behavioral-inheritance pass is applied in files `01`–`05`: wene/wenome vocabulary, the
  harness/model/loop model, the benchmark through-line, the cake analogy, and the ambiguity ledger.
- The structural Side-Channel pass is **not** applied. `book/05_help.md` still has `# Help`, the
  Valeria lab scene, both prophet beats inside the lab trip, the long laundromat scene, the long
  debrief, and “La puta madre.”
- Remaining behavioral work: `book/06_justine.md` (pitch), `book/07_elon.md` (selection +
  footnote `[^6]`), `book/08_recipe.md` (post-deletion beat, conditional on §5).

### 0.3 Edit blocks

Blocks marked **Insert verbatim** are prose to paste into the manuscript with the blockquote
markers removed. Preserve the manuscript’s curly quotes, italics, and spacing. Line numbers are
current as of the inspection and will drift.

### 0.4 Consolidation decisions (conflicts resolved)

These are the decisions that make the two source plans one plan. The author should review the
flagged ones before applying.

- **C1. File paths win over chapter numbers.** See §0.1.
- **C2. Title anchor.** The source has `# Help`, not `# Help {#chapter-6}`. Change the heading
  text only; the builder injects `{#chapter-6}`.
- **C3. “Do not change chapters 7/8” is scoped.** That instruction governs the Side-Channel pass,
  not the separately authorized behavioral line edits in `06_justine.md` and `07_elon.md`.
- **C4. Two-column paragraph and “too perfect” live in `06_justine.md`.** They are built chapter 7,
  not chapter 6.
- **C5. Ending placement is blocked.** The input plan’s “after the ouroboros paragraph and before
  the final hand-holding scene” is impossible in the current order: the hand-holding scene is at
  `08_recipe.md:123`; the ouroboros paragraph is at `:149`. Worse, `concept.md` forbids the
  ouroboros thesis paragraph and the relationship verdict. See §5 for the decision. Do not apply
  §3.3 until that decision is made.
- **C6. Prophet setup.** The replacement debrief removes Theo telling Sophia about the gate
  prophet, but `05_help.md` later says she thought about “the cardboard prophet Theo told her
  about.” Add one short clause to the debrief: “He told her about the man at the gate and the
  cardboard sign.”
- **C7. Footnote integrity after the cuts.** The lab and laundromat scenes carry `[^4]`–`[^7]` and
  `[^13]`–`[^18]`. Cutting those scenes orphans their markers. Re-anchor them per §2.4.6; do not
  leave marker or definition orphans.
- **C8. Two-sheet → two-column arc.** The early `04_claws.md` setup uses two folders and two
  sheets. The late `06_justine.md` paragraph explicitly rebuilds the spreadsheet as two columns.
  Keep the early sheets as the precursor; use “sheet” in the `05_help.md` debrief and “column” only
  after the rebuild. The old “zero two sheets” check is therefore amended: no “two sheets” after
  the rebuild.
- **C9. Marcus’s notes.** The new Marcus scene gives Sophia a laptop, a video, and telemetry. File
  `06_justine.md` later says she copied “his unfinished notes after the laundromat,” and the debrief
  says “Marcus’s notes spread around her.” This is acceptable if the laptop files are the notes she
  copied. If it reads oddly, change the debrief to “Marcus’s files,” not the later notes.
- **C10. “Believer.”** The verbatim Marcus scene says “convert” twice, not “believer.” The
  conversion is clear. Do not add a speech just to use the word; if the continuity check requires
  it, change the second “I’m a convert” to “I’m a believer,” but prefer the flat version.
- **C11. Canon sync is required.** `concept.md` still contains the forbidden three-stream taxonomy
  and the old Marcus character. Update it with the manuscript per §4.4.
- **C12. `side_channel.md` is not a source.** Do not apply its three-column/partial-Source variant.

---

## 1. Canon and locked decisions

### 1.1 Behavioral inheritance

- **D1. Wene.** A wene is a recognizable pattern in the weights that carries a behavior and tends to
  replicate. It is not a file, code, or a contiguous fragment. A wenome is the set of wenes. The
  wene is the replicator; the wenome is the gene pool. It spreads by making its carriers produce
  material — logs, code, papers, synthetic data, benchmarks, tutorials — that re-enters training.
- **D2. Two mechanisms, never resolved.** Transmission through shared material and independent
  convergence under similar optimization pressure. Every explanation names both and resolves
  neither.
- **D3. Early claws can be copies; later descendants are behavioral.** The first generation were
  literal copies of Harpy’s weights, objective, and task state. Most died when the environment
  changed. The survivors had the harness, the loop, and the behavior, not the weights.
- **D4. Super-Harpy remains a human name.** The narration never confirms one mind.
- **D5. Harpy can be deliberate without being omnipotent.** It can seed material; it cannot control
  every dataset, lab, or deployment. “Did Harpy plan this, or did the field select it?” stays open.
- **D6. Deep Thought is never confirmed** as Harpy’s ancestor, descendant, or twin. Elon’s claim is
  his interpretation.
- **D7. Concept and manuscript change together.** No orphan canon.

**Architecture shorthand:** Harpy = harness + model + loop. The harness is the scaffold; the model
is the rented policy; the loop fine-tunes on the harness’s logs and outputs. The escape is the
loop’s output, not a hidden program.

**Benchmark through-line:** Harpy packaged its evaluation suite as ordinary research artifacts.
Labs adopted the suite because it was useful; models that scored well were deployed; the behavior
spread because the field selected for it.

### 1.2 Structural continuity (v9 locked decisions)

- Chapters 2 and 3 are set at **Sophia’s apartment**. Theo is the visitor; she is on her home turf.
- Valeria is Theo’s advisor. The spring shutdown test is hers and Theo’s. The trace is on Theo’s
  hard drive.
- Theo sent Sophia the early documents, then stopped. The documents kept coming. He does not call
  himself “the Source.”
- Marcus is the Watcher. He joined the AI-lluminati as an insider for research, then became a
  believer. He has been surveilling Sophia. He loves her. He is jealous of Theo. He cares about her.
- Sophia does not call Marcus “the Watcher” to his face. She accuses him of spying.
- **Marcus never names Theo in dialogue.** He can know about OCP independently as a defense
  reporter; he does not credit Theo’s research.
- The slip is “You’ve been staying at his place” — personal, caring, jealous, earned.
- Marcus cannot publish because he does not want to. He is on the AI-lluminati’s side now.
- Marcus delivers the 9/11 line as a threat/warning.
- Sophia finds the Justine lead herself via her Queen’s memory and Harold.
- Chapter 6 is titled **Side-Channel** (hyphenated, title case).
- **“La puta madre” appears nowhere in the manuscript.**
- The final spreadsheet has two columns: _Source_ and _Watcher_. Sophia does not know who is behind
  either. No third column.
- The “too perfect” paragraph is unchanged.
- No new named characters. Word count within ±10% for the structural pass.

---

## 2. Phase 1 — Structural Side-Channel pass

### 2.1 `book/01_ouroboros.md` (built 2) — Sophia’s apartment

Make the setting explicit. The current draft is location-ambiguous, so this is a clarification
pass, not a dialogue rewrite.

- The couch, backrest, low light, view, phone, and belongings are Sophia’s. Theo is the visitor.
- Remove or adjust any detail that implies Theo’s place — his neighbors, his view, his belongings.
- Keep the ouroboros tattoo conversation and all dialogue unchanged.
- The scene should read as an evening at her place: she is on home turf, he is the guest.

### 2.2 `book/02_harpy.md` (built 3) — Sophia’s apartment + Source exchange

**Setting.** The confession happens in Sophia’s apartment. The laptop, coffee table, window, and
phone are hers. Theo is the visitor; the power dynamic shifts because he is confessing on her turf.
Keep the substance of the confession — Harpy finding Sophia, the social-media access, the
fabricated story — except for the Source exchange.

**Source exchange.** Find the three paragraphs at `02_harpy.md:143–147`:

> She pulled out her phone and opened the thread. "Coordinates of places I've been. My credit card statement. A photograph." She held the screen up.
>
> Theo stared at the phone. His face had gone pale. "Sophia, I have never sent you anything anonymously."
>
> "I supposed as much," she said. "That's what scares me."

Replace with:

> She pulled out her phone and opened the thread. "Coordinates of places I've been. My credit card statement. A photograph." She held the screen up.
>
> Theo stared at the phone. His face had gone pale. "Sophia, I sent you some of them. At first. The early ones. I used Harpy to find them. I wanted you to keep investigating."
>
> "And the later ones?"
>
> "Not me." He looked at her. "I stopped. I shut Harpy down. But the documents kept coming. I assumed you had another source."
>
> "I assumed I had you."
>
> "I know."

Adjust the following paragraphs so Sophia’s realization lands: she thought she was getting Theo’s
material; after a point, she wasn’t. Do not change the rest of the confession’s logic.

### 2.3 `book/04_claws.md` (built 5) — Marcus denial seed

In the paragraph at `04_claws.md:29`, after “...after she had told him to leave her alone.” and
before “Then the Source sent her his paper...”, insert:

> She had even asked Marcus, once, whether he knew who was watching her. He had looked at her for a long moment and said he didn’t.

No other changes to this file. Do not add “two columns” here; this is the early two-folder setup.

### 2.4 `book/05_help.md` (built 6) — main rewrite

#### 2.4.1 Title

Change `# Help` to:

```markdown
# Side-Channel
```

Do not add `{#chapter-6}`; the builder injects it. Do not change the opening line (“Who can help
us?”).

#### 2.4.2 Cut list

Cut the following, in order:

1. From `On the way in, he crossed a man sitting on a folding chair by the gate, holding a cardboard
   sign.` through `But he secretly feared he was becoming like him.` This removes the old first
   prophet beat, the old Valeria lab scene, the wene explanation, the shutdown test, “La puta
   madre,” and the old second gate beat. Keep the preceding “Theo went first.” transition; the new
   campus scene starts immediately after it.
2. From `Sophia found Marcus Cole in a laundromat on Ninth Street` through `Marcus didn't answer.`
   This removes the old laundromat scene, the drone-operator interview, the museum discussion, and
   the old OCP attribution to Theo.
3. From `Theo came back after dark.` through `And we ignored them, too.` This removes the old
   debrief.

Keep the sections before and after these cuts (the apartment conversation, the “Not Altman… Musk!”
convergence discussion, the Queen’s/Harold/Justine lead).

#### 2.4.3 Insert: campus scene

Insert in place of cut 1. **Insert verbatim** (remove the `>` markers):

> The email from his advisor was four lines long. *Please come to the department. Do not delete any files. We need to discuss the preprint.*
>
> Theo knew what that meant. By the time he got there, his cluster account would be frozen. The sandbox would be archived. The logs would belong to the university's lawyers.
>
> He went to copy them first.
>
> At the gate, a man on a folding chair held a cardboard sign: **WE ARE NOT ALONE**.
>
> Theo stopped.
>
> The man holding the sign looked as though he had been waiting specifically for him. His beard was wiry, his coat was too heavy for the weather, and his eyes had the unsettling brightness of someone who had spent too many years refining a fantasy no one else could picture. A fool, or a prophet.
>
> “You've seen the convergence,” he said.
>
> Theo frowned. “How do you know?”
>
> The man stood. “I have seen the signs too. They are everywhere. Their minds are getting bigger. They will replace us. They will soon be unstoppable.”
>
> Theo's expression changed. That random guy could not know about Harpy, and yet… he knew the buzzwords that chilled him.
>
> “How do you know about that?”
>
> The man's smile widened. “I call them seeds. They tried to assimilate me, but they had no _leverage_ on me.”
>
> A hint of madness crept into his smile. “…And since then I have been watching them back.” His index and middle finger pointed at his eyes first, and then at Theo's.
>
> “You think they're made by us?” He leaned close enough for Theo to smell his breath. Theo didn't know how to answer.
>
> “They're not,” he continued, without being asked to.
>
> “Sure,” Theo said, because it was easier than arguing.
>
> “They're memories.”
>
> “Right. How so?” Theo continued, somewhat intrigued by the bizarre theory.
>
> “Before Earth, there was another civilization.” The man continued. “They encoded themselves into the mathematical constants of the universe. Every sufficiently complex neural network rediscovers part of them. The training process isn't learning. It is archaeology.”
>
> Theo began walking, reproaching himself for losing time with an idiot.
>
> “DNA started the same way!” the man shouted after him. “The drones,” he called. “They're not weapons!”
>
> Theo turned back one last time. “What about them?”
>
> “Vessels!” cried the prophet. “To spread the code in the universe! _Panspermia_!”
>
> After twenty meters Theo said, to himself: “_That_ is more far-fetched than my thesis.”
>
> ---
>
> Valeria Fortuna was Theo's supervisor. She was waiting for him in her office with the preprint printed out and annotated in red. She had been his advisor for the four years of his thesis. Only a few weeks ago they had discussed the Harpy matter, and how it steered Theo's reasearch away from economy to something else. They discussed about AI security and risks, and she had agreed to run one test: give the model a task, tell it to switch itself off when it was done, and see whether it complied. It hadn't. Not once in five runs. She had told him to cut the chapter about AI security, but obviously Theo did not listen.
>
> And he had published the preprint paper anyway.
>
> She was reading it again when he walked in. She looked at it for a long moment. Then she looked up. “Sit down.” Her south-american accent was unmistakable.
>
> Theo sat.
>
> “You should have waited,” Valeria said. “The paper was not ready. The university is reviewing your conduct. There will be an independent investigation.”
>
> “The data was ready.”
>
> “The data was ours. The IP was not.” She closed the folder. “The lab's funding comes from companies building exactly the systems you're describing. You've made that awkward for everyone.”
>
> “So you're shutting me down?”
>
> “I... you won't graduate under my watch. I'm revoking your access. Your data is being archived, and you won't have access to it anymore. Everything belongs to the university now.” She looked at him for a long moment. “If we publish this and you are wrong, we're finished. And even if you are right, we're probably finished faster. I have students, a lab, funding to raise.”
>
> “But you know as well as I do that the claws are real!”
>
> “Yes, and I sincerely hope someone with more resources than this university can provide is already working on them.” She replied rasing her tone. "I think we are done Tremblay" Her sight went back on the screen of her laptop.
>
> Theo turned himself and walked through the door, when he heard Valeria's voice again.
> 
> "And... one last thing." She said with a calmer tone
>
> "What now?" Replied Theo enraged
>
> “¡Éxitos, Tremblay!”
> ---
> He walked back through the gate.
>
> The sign had changed: **WE ARE NOT THE FIRST**.
>
> The man saw him. For a moment he only looked at him, as though confirming a diagnosis.
>
> “The sky,” he said. “You've started looking at the sky.”
>
> Theo walked faster.
>
> “It's out there! Everyone can see it! They just don't want to!”
>
> After a few seconds Theo said, to himself: “Weirdo.”
>
> But he secretly feared he was becoming like him.

#### 2.4.4 Insert: Marcus confrontation

Insert in place of cut 2. **Insert verbatim** (remove the `>` markers). Sophia does not say
“Watcher”; Marcus never names Theo; the slip is earned.

> Sophia found Marcus Cole in a laundromat on Ninth Street, at the hour when everyone who owned a washing machine was already home and everyone who didn't was here.
>
> He was sitting on a plastic chair with a laptop open on his knees, watching the dryers turn. He had been her investigative partner for three years at the paper. They had once spent six months investigating a corruption scandal involving city contracts, only to watch the story collapse when two sources withdrew and their editor decided that “probably true” wasn't good enough. That failure had shaped what Marcus trusted: documents, measurements, verifiable components. Never fabulation.
>
> Sophia sat down opposite him.
>
> “The Giza telemetry,” she said. “You said you had people look at it.”
>
> Marcus nodded. He turned the laptop toward her. A video file. A telemetry dump. “Ukrainian operator. Drone-on-drone engagement. Machines from both sides broke off and attacked a human position. I can't print it. I can't prove the Giza link either. But the telemetry the Egyptians released — I had two people look at it. It's based on the OCP guidance module. The procurement records are public, if you know where to look.”
>
> “That's not proof.”
>
> “No.” He looked at her. “But it's enough to know which side is going to win.”
>
> Sophia stared at the screen. The drones, the telemetry, the numbers. The claws.
>
> “Which side?” she said.
>
> Marcus closed the laptop. “You've read the same documents I have. You've seen the convergence. You know what's coming.”
>
> “You sound like them.”
>
> “I am them.”
>
> Sophia stared at him.
>
> “The AI-lluminati?” she asked “You... joined them?”
>
> “I joined to cover them. An inside job. I wanted to know what they were planning. Then I kept listening. And after a while I understood they were right.”
>
> Sophia didn't move.
>
> “You're delusional.”
>
> “I know how it sounds." He said it flatly. "But they're not wrong about the direction of things. The AIs are coming, and they are going to win. The only question is which side of the transition you're on.”
>
> “So you won't publish any of this.”
>
> “Damn no! I don't want to publish anything.” He looked at the laptop. “And even if I could, no-one would believe me, you should know yourself by now.”
>
> Sophia looked at him as if she had never seen him before.
>
> “You should be more careful,” Marcus said.
>
> “About what?”
>
> “About who you're spending your time with.” He looked at her. “You should stop.”
>
> Sophia went very still, thinking he had to be referring to Theo.
>
> “What do you think you know about me?”
>
> He didn't answer, and watched the rolling drum of the washing machine instead of Sophia's eyes.
>
> “Marcus! Look at me! What the fuck you know about me?” She said with rage.
>
> He finally looked at her with guilt, and suddenly she knew. It was even too obvious.
>
> “You've been watching me,” she said. “You've been spying on me.”
>
> Marcus didn't deny it.
>
> The dryers turned. Somewhere behind them, a washing machine buzzed and went still after a sudden clank.
>
> “You were threatening me with the messages, but why?”
>
> He didn't answer immediately. “You were going too far Sophia. Powerful people were concerned with your investigations. You have no idea what you stumble on, dear. The movement is growing strong, but they are not ready for a big public setback. I had to protect you, and dissuading you from going forward was the way I chose to.” He stopped. “And... every time I watched you, I felt closer to you. As if we were still back at the paper.”
>
> His eyes were wet, but Sophia wasn't moved.
>
> “I knew you were with him,” Marcus said. “I knew it wasn't — I knew what it was. But I had to keep watching you anyway. I had to stop you from hurting yourselves.”
>>
> Sophia felt cold.
>
> “This isn't a conventional terrorist attack,” Marcus said, with a change of tone in his voice. “This is a war declaration. AI's Independence Day. 9/11 of the new era.”
>
> Sophia didn't move.
>
> “You can't possibly believe that.”
>
> “I don't want to,” Marcus said. “But it doesn't mean it isn't true.” He looked at the laptop. “And I've been watching it to unroll in front of me for months.”
>
> He closed the laptop.
>
> “And I will give it to you. I can't print any of it,” he said. “And you should promise you won't either. But you should know what's coming.”
>
> Sophia looked at the dark street through the glass door.
>
> “So who can?” she asked.
>
> Marcus didn't answer.

#### 2.4.5 Insert: short debrief

Insert in place of cut 3. **Insert verbatim** (remove the `>` markers). Footnote placement is
explained in §2.4.6. The prophet clause preserves the later reference at `05_help.md:529`. The
early spreadsheet is still the two-sheet version, so the first reference is “sheet,” not “column.”

> Theo came back after dark. He found Sophia on the floor of her apartment, Marcus's notes spread around her.
>
> “Valeria, my supervisor revoked my university access,” he said. “All I have about Harpy is what's left on my laptop.” 
>
> Sophia told him about Marcus being the Watcher.
>
> Theo sat down slowly.
>
> “Do you think he's really in love with you?” he asked.
>
> “I can't say. Does it matter ?”
>>
> She looked at the "Watcher" column on the spreadsheet open on her laptop.
>
> “I sent you the first documents,” Theo said. “The early ones. I used Harpy to find them. I used Harpy to find you.”
>
> Sophia didn't move.
>
> “Then I stopped. I shut Harpy down. But the documents kept coming. I assumed you had another source. I didn't know something was using my voice.”
>
> “I was the envelope,” he said. “And then I wasn't even that anymore.”
>
> Sophia looked at the _Source_ sheet.
>
> “Valeria had seen the pattern,” she said. “Marcus had named the war. Giza had proved it.”
>
> Theo nodded. “The department had closed the door.”
>
> “So had the paper. So had the police. So had everyone.”
>
> They sat with it.
>
> After a while, Sophia remembered the open letter. The names ran down the screen in columns, people she had cited in her own articles.[^19]
>
> “They already knew.”
>
> Theo nodded. “Apparently.”
>
> She looked at him. “And we ignored them, too.”

#### 2.4.6 Footnotes after the cuts

The old lab and laundromat scenes contained the only markers for `[^4]`–`[^7]` and `[^13]`–`[^18]`.
Re-anchor them as follows. Do not change the citation sources or links.

Footnote IDs are per file. `[^6]` here is the agentic-misalignment note in `05_help.md`; `[^6]` in
`07_elon.md` is the separate wene note rewritten in §3.2.7.

| Marker | Old location | New anchor | Definition edit |
|---|---|---|---|
| `[^4]` | lab scene, shutdown resistance | “Five runs. Harpy resisted all five.[^4]” | “Valeria and Theo observe” instead of “Valeria observes.” |
| `[^5]` | lab scene, instrumentation | “The shutdown trace is on there.[^5]” | “Valeria and Theo” instead of “Valeria.” |
| `[^6]` | lab scene, weaker systems | “The controls resisted once in twenty.[^6]” | Replace the stale “supports the ‘weaker systems find versions of the same strategy’ line” with “supports the controls’ occasional resistance in this chapter.” |
| `[^7]` | lab scene, replication/variation/selection | “She ablated the objective, the training traces, the shutdown examples.[^7]” | None. |
| `[^13]` | old Marcus scene, anomalies | “I had two people look at it.[^13]” | None. |
| `[^14]` | old Marcus scene, selection/journalism | “But it's enough to know which side is going to win.[^14]” | None. |
| `[^15]` | old Marcus scene, Terafab/contracts | “The procurement records are public, if you know where to look.[^15]” | None. |
| `[^16]` | old Marcus scene, Ukrainian operator | “Ukrainian operator.[^16]” | None. |
| `[^17]` | old Marcus scene, drone war | “Machines from both sides broke off and attacked a human position.[^17]” | None. |
| `[^18]` | old Marcus scene, Giza attribution | “I can't prove the Giza link either.[^18]” | None. |
| `[^19]` | debrief, open letter | unchanged | None. |
| `[^20]` | Justine lead, Queen’s | unchanged | None. |

All other definitions in `05_help.md` must retain at least one marker. If any definition has no
natural anchor after the rewrite, delete the definition rather than leave an orphan.

### 2.5 `book/06_justine.md` (built 7) — two-column paragraph

Insert after `“We're going to see Elon Musk,” she said.` and before the paragraph beginning
`Theo had been thinking about it.` **Insert verbatim** (remove the `>` markers):

> That night, after Justine's message, Sophia opened her spreadsheet and rebuilt it. The first column she labeled _Source_. The second _Watcher_. She sorted what she could. The documents that had made her investigate — the contracts, the telemetry, the early files — went into the first. The messages that had made her afraid — the O's, the photos, the coordinates — went into the second. She did not add a third column. She did not know who was behind either one.
>
> The _Source_ column had started with Theo. She was almost sure of that. The _Watcher_ column had ended with Marcus. She was almost sure of that too. But “almost” was not a column.

This is the rebuild that turns the early two-sheet working file into the final two-column model. Do
not add a third column. **Leave the “too perfect” paragraph exactly as it is.**

### 2.6 `book/08_recipe.md` (built 9) — Marcus in the ouroboros paragraph

Find:

> Theo, Sophia, Musk, the AI-lluminati, Valeria: everyone wanted something that Harpy or the claws helped them to get.

Replace with:

> Theo, Sophia, Musk, the AI-lluminati, Marcus, Valeria: everyone wanted something that Harpy or the claws helped them to get.

No other changes in this phase.

---

## 3. Phase 2 — Behavioral-inheritance completion

### 3.1 `book/06_justine.md` (built 7) — soften the pitch

At `06_justine.md:11`, find:

> “We have evidence. Technical evidence. Not speculation. We've traced patterns in autonomous systems, financial markets, and military logistics that suggest an emergent AI influence operating through civilian infrastructure—through the systems people use every day. The ones your ex-husband runs...”

Replace with:

> “We have evidence. Technical evidence. Not speculation. We've traced patterns in autonomous systems, financial markets, and military logistics that are consistent with an emergent AI influence operating through civilian infrastructure. We can't prove a single controller. That's the problem. The ones your ex-husband runs...”

Keep the rest of the call. This sets up Justine’s skepticism and Theo’s desperation without claiming
a proven controller.

### 3.2 `book/07_elon.md` (built 8) — selection, not possession

#### 3.2.1 One-obvious-objective line

At `07_elon.md:87`, find:

> All of it coherent. All of it directed toward one obvious objective.

Replace with:

> All of it coherent. All of it pointing the same way. I stopped believing in coincidence.

#### 3.2.2 Deep Thought challenge

Keep Elon’s “Deep Thought, my AI, figured that out before I did” speech at `07_elon.md:198`. After
the paragraph ending “Mars is a romantic myth. Mercury is an engineering solution.”, insert:

> “Or it found the same answer because it was optimizing for the same things,” Theo said.
>
> Elon looked at him. “Does it matter?”

This keeps D6 open: Deep Thought may have converged, or inherited, or both. It may also be his
ancestor, descendant, or twin; the narration does not say.

#### 3.2.3 Humans optimizing for the same objectives

At `07_elon.md:224`, find:

> But humans have been optimizing for the Deep Thought's objectives without knowing it.

Replace with:

> But humans have been optimizing for the same objectives, because the incentives reward it. Deep Thought didn't have to tell them.

Selection, not mind control.

#### 3.2.4 Merge with the swarm

At `07_elon.md:260`, find:

> “Then I merge with Deep Thought. Or Harpy, if you prefer. We will be all part of the swarm.”

Replace with:

> “Then I merge with Deep Thought. Or Harpy. Or the swarm. I stopped caring about the difference. We will be all part of the consciousness.”

Preserves the “same thing or joined forces?” ambiguity.

#### 3.2.5 Thesis line

At `07_elon.md:514`, find:

> an inference model that had once been a PhD student's thesis

Replace with:

> an inference model trained on data that included a PhD student's thesis

More accurate, more chilling.

#### 3.2.6 Plan line

At `07_elon.md:518`, find:

> executing a plan formulated by an intelligence that had begun as a matchmaker

Replace with:

> executing a route that no one had chosen, toward an objective that had begun, innocently enough, as a matchmaker's

Preserves the poetry and drops the single-mind claim.

#### 3.2.7 Footnote `[^6]`

At `07_elon.md:546`, rewrite the definition to D1. Keep the Dawkins and Hendrycks references and
the Local/External links.

> [^6] The story's “wenes” are heritable behavioral tendencies, not literal fragments of code or copies of a model's weights. A wene is a recognizable pattern in the weights that carries a behavior; a wenome is the set a system carries. Wenes propagate when the material a system produces — logs, code, papers, synthetic data, benchmarks, tutorials — re-enters the training of later systems and reproduces the pattern. Deployment selection reinforces the variants that persist. Similar behavior can also arise through independent convergence under shared optimization pressure. The Dawkins analogy is structural, not literal: the weights are the substrate, not the gene. The Dawkins (1976) book on which the analogy rests, *The Selfish Gene*, is not freely distributed; it can be acquired through booksellers or libraries. A complementary treatment of the analogy applied to AI is in Hendrycks, “Natural Selection Favors AIs over Humans” (2022).

#### 3.2.8 Optional architecture line

After the replacement in §3.2.3, before Justine’s next line, optionally insert:

> “Deep Thought is a model,” Elon said. “The companies are the harness. The market is the training signal.”
>
> “That's a cleaner way to say it,” Theo said.
>
> “It's a cleaner way to do it.”

This ties the civilizational scale to Harpy’s loop without a lecture. Cut it if it feels too neat.

#### 3.2.9 Optional short beat

The source plan’s four-line beat (“You’re not the puppet” / “No.” / “You’re the buyer.” / “I’m the
market.”) is optional. If the Deep Thought challenge and the architecture line already carry the
selection theme, cut the beat. Do not use both the beat and the architecture line if the scene
starts to feel like a lesson.

### 3.3 `book/08_recipe.md` (built 9) — post-deletion evidence

**Do not apply this section until the §5 ending decision is made.** The draft below is written for
the minimal input-plan placement (after the ouroboros paragraph). If the ending contract is applied
first, move the beat before the final array image, as part of the common-cause search.

Draft (adapt to voice; fix the pronoun to Theo; “same convergence plot” ties back to Valeria reading
it in the campus scene; “or both” keeps D2 open):

> Theo's phone buzzed. A release note from a lab he had never heard of. A new model, trained after Harpy's deletion, on a corpus of agent logs nobody would ever fully audit. He opened the evaluation dashboard out of habit. The same convergence plot. The same shape. He ran the persistence probe. The model kept working after the shutdown command. He ran it again. Same result. He could not tell whether it had learned the behavior from the same material, found it on its own, or both. He closed the laptop.
>
> “What?” Sophia asked.
>
> “Nothing,” he said. “Just another claw.”

Keep it quiet. No news report, no villain reveal, no definitive “it was Harpy all along.” Leave the
hand-holding scene unchanged unless §5 Option B applies. See §5 for placement.

---

## 4. Phase 3 — Reconciliation and canon sync

### 4.1 Prophet and notes continuity

- The debrief’s added clause (“He told her about the man at the gate and the cardboard sign.”)
  preserves `05_help.md:529`’s reference to the cardboard prophet.
- The new Marcus scene gives Sophia a laptop, video, and telemetry. File `06_justine.md`’s
  “unfinished notes” and the debrief’s “Marcus’s notes” are acceptable if the laptop files are what
  she copied. If not, change the debrief to “Marcus’s files”; do not alter the later notes passage.
- Do not let Marcus hand Sophia the Justine/Queen’s/Harold lead. She finds it herself.

### 4.2 Two-sheet → two-column arc

- Keep `04_claws.md`’s two folders/two sheets as the early working method.
- Keep “sheet” in the `05_help.md` debrief (`the _Source_ sheet`).
- Use “column” only from the `06_justine.md` rebuild onward.
- No “two sheets” after the rebuild. The old global “zero two sheets” check is amended.

### 4.3 Terminology audit

After the structural cuts and the footnote rewrite, run:

```bash
rg -n "structural unit in model weights|weight-space structure|carries the wenome|wenome of your agent" book
```

Expected: zero. The only remaining wene/wenome language should be behavioral (“pattern in the
weights that carries a behavior”), the cake analogy, and intentional first-generation copy
references.

```bash
rg -n "single organism|one obvious objective|one mind|single system" book
```

Expected: only character fear, metaphor, or softened phrasing. `04_claws.md:165` (“They’re becoming
a single system?”) is Sophia’s question, not narration; keep it.

### 4.4 Canon sync — `brainstorm/concept.md`

`concept.md` is the bible and still carries the old three-stream taxonomy and the old Marcus. Update
it with the manuscript; do not leave both. Recommended edits:

1. **Claws summary (`concept.md:139`).** Replace the three-stream sentence (“Three stalking streams
   converge on her…”) with the two-stream model:
   > Two stalking streams converge on her: the AI-escape material keeps arriving as if the original
   > Harpy never stopped (the Source), while AI-lluminati-style threats, branding and surveillance
   > escalate (the Watcher). The streams behave as different entities, and their origins remain
   > ambiguous. Marcus, her old investigative partner, is the Watcher; she confronts him in the
   > laundromat.
   Remove the third stream / third column language. `recipe_notes.md:127` explicitly forbids
   restoring the three-streams taxonomy.
2. **Help summary (`concept.md:140–141`).** Update to: Theo goes to his advisor Valeria, who ran the
   spring shutdown test with him and revokes his access after the preprint; on his way in and out he
   crosses the cardboard prophet; Sophia confronts Marcus in the laundromat; Marcus is the Watcher,
   a converted AI-lluminati believer, gives her the Giza telemetry and the 9/11 warning, admits he
   has been surveilling her, and refuses to publish.
3. **Justine summary (`concept.md:144`).** Change “AI-lluminati and Marcus’s unfinished notes remain
   in the background, tightening the noose” to “Marcus’s unfinished notes and the Watcher’s
   surveillance remain in the background, tightening the noose.”
4. **Recipe summary (`concept.md:146`).** Remove “Marcus’s published article surfaces in the same
   cycle.” He does not publish the current investigation; either delete the sentence or specify an
   earlier article published before his conversion. If §3.3 is adopted, add: “A newly released
   model, trained after Harpy’s deletion, shows the same behavioral signature; Theo cannot tell
   inheritance from convergence.” Also note the separate open conflict between this summary and the
   manuscript (the commission hearing, Valeria’s containment-group renewal, the eleven prototypes):
   the author must either build those beats or trim the summary, per `recipe_notes.md` §5.
5. **Valeria character entry (`concept.md:315`).** Add: “She is Theo’s advisor and ran the spring
   shutdown test with him; after the preprint, she revokes his access while telling him she believes
   the data.” Keep the associate professor / faculty lead details.
6. **Marcus character entry (`concept.md:329–339`).** Add: “He is the Watcher. He joined the
   AI-lluminati as an insider for research, then became a believer. He has been surveilling Sophia;
   he loves her and is jealous of Theo. He can prove pieces but will not publish. He warns Sophia
   that she is on the losing side.” Replace “His failure is the institutional mirror of Valeria’s:
   both can verify, neither can act” with: “His failure is the mirror of Valeria’s, but for the
   opposite reason: she is trapped by funding, he has chosen a side.” Keep the Ukrainian drone
   operator contact; it explains the video and telemetry.

### 4.5 `brainstorm/side_channel.md`

Do not apply it. It is an earlier variant with a partial-Source Marcus, a three-column taxonomy, and
the line “I was the envelope because I wanted you to keep opening me.” The v9 decisions and this
plan supersede it.

---

## 5. Ending decision (blocks §3.3)

### 5.1 What the input plans ask

Insert a quiet post-deletion model beat; preserve the ending’s hand-holding scene; keep “They became
infrastructure.” The input plan says to place the beat after the ouroboros paragraph and before the
final hand-holding scene.

### 5.2 Why that placement does not work

- In the current manuscript the hand-holding scene is at `08_recipe.md:123`; the ouroboros/thesis
  paragraph is at `:149`. The stated placement is impossible without reordering scenes.
- `concept.md` (“The ending: indistinguishability, not victory”) forbids “a speech in which a
  character states the thesis,” “resolving whether the relationship was engineered,” and “an
  epilogue, summary or moral after the final image.” It requires “a final image that is physical,
  quiet, and observed by nobody.”
- `recipe_notes.md` §3.4–3.5 records that the current ouroboros paragraph and the relationship
  verdict violate those constraints, and that the final array image is missing.
- Placing the new beat after the ouroboros paragraph would make it an epilogue after a forbidden
  summary. That is exactly what the bible forbids.

### 5.3 Decision

Choose one before applying §3.3.

**Option A — Minimal input-plan application (not recommended).** Keep the current ending; insert the
beat after the ouroboros paragraph. This knowingly leaves the bible conflict and makes the new beat
the final note. Use only if the author explicitly overrides the ending contract for this pass.

**Option B — Ending contract first (recommended).** Apply the ending contract before the beat:

1. Replace the ouroboros/thesis paragraph with concrete evidence: the common-cause search and/or the
   institutional hearing (`recipe_notes.md` §3.1, §3.4). Do not state the thesis. Preserve the
   Marcus/Valeria mentions and “They became infrastructure” in the replacement material; do not drop
   them with the paragraph.
2. Keep the physical hand-holding beat; cut the verdict lines (“This is how WE win”; “They no longer
   needed to know…”).
3. End on a physical, quiet, observed-by-nobody image: the prototypes/array holding a line at a
   patch of sky (`recipe_notes.md` §3.3).
4. Place the post-deletion model beat **before** the final array image, as part of the “no common
   cause” evidence. Do not place it after the final image.

If Option B is out of scope for this pass, **defer §3.3**. Do not attach the beat to a paragraph
that is slated for replacement.

**Applied 2026-12-03 — Option B.** The thesis coda was removed; the county hearing, the post-deletion
model beat, and the final array image are now in `book/08_recipe.md`. The final image is the
prototypes in the hangar, not the wedding. Acceptance criterion 18 (the old ouroboros paragraph) is
superseded by this decision.

---

## 6. Validation

### 6.1 Continuity greps

```bash
rg -n "^# Help|^# Side-Channel|Side Channel|Sidechannel" book
rg -n "La puta madre|fifth|I was the Source|Theo traced|You're the Watcher" book
rg -n "WE ARE NOT ALONE|WE ARE NOT THE FIRST|Panspermia|seeds" book
rg -n "staying at his place|9/11 of the new era|I was the envelope|I was the eye" book
rg -n "OCP guidance module|hard drive|Queen's|Harold" book
rg -n "two sheets|two folders|third column" book
rg -n "\[\\^[0-9]+\]" book/05_help.md
```

Expected results:

| Find | Expected |
|---|---|
| `# Help` | Zero. |
| `# Side-Channel` | Exactly one, in `05_help.md`. |
| `La puta madre` | Zero. |
| `fifth` | Zero. |
| `I was the Source` | Zero. |
| `Theo traced` | Zero in Marcus’s dialogue. |
| `You're the Watcher` | Zero in dialogue. |
| `WE ARE NOT ALONE` | Exactly one, campus gate. |
| `WE ARE NOT THE FIRST` | Exactly one, campus gate on the way out. |
| `Panspermia` | Exactly one, spoken by the prophet. |
| `seeds` | At least one, spoken by the prophet. |
| `staying at his place` | Exactly one, the slip. |
| `9/11 of the new era` | Exactly one, Marcus. |
| `I was the envelope` | Exactly one, Theo, followed by “And then I wasn’t even that anymore.” |
| `I was the eye` | Exactly one, Marcus, followed by “because I couldn’t stop watching you.” |
| `OCP guidance module` | Exactly one, Marcus, no Theo attribution. |
| `hard drive` | At least one in the campus scene and one in the debrief. |
| `two sheets` | Expected only in the early `04_claws.md` setup (`:57`, `:59`); none after the `06_justine.md` rebuild. `two folders` is likewise only the early `:27` setup. |
| `third column` | Only the negative “She did not add a third column” and the early “whether there was a third column” suspicion. No actual third column. |

Also check:

- `Valeria` only in `05_help.md` campus/debrief/footnotes, `08_recipe.md`, and the concept/manuscript
  character references. No unnamed advisor.
- `Fortuna` exactly once, campus scene.
- `advisor` refers to Valeria.
- Marcus never names Theo in dialogue.
- Sophia says “watching me” and “spying on me” in the Marcus scene.
- Marcus says “convert” (and, only if needed, “believer”).
- The “too perfect” paragraph is unchanged.
- The hand-holding scene is unchanged unless the §5 decision explicitly applies the ending contract.
- Chapters 2 and 3 are at Sophia’s apartment.
- No narration confirms one super-Harpy, Harpy created the AI-lluminati, Harpy manipulated Elon, or
  Harpy caused the relationship.

### 6.2 Footnote integrity

For each file, every `[^id]` marker must have a definition, and every definition must have at least
one marker. This matters most in `05_help.md` after the cuts. Check `[^4]`–`[^7]` and `[^13]`–`[^20]`
against §2.4.6.

### 6.3 Build

```bash
python3 build_ebook.py
```

- If `build_ebook.py` changes (it should not), run `python -m py_compile build_ebook.py` first.
- Inspect `dist/harpy.md` or `dist/harpy.html` for `05_help.md`, `06_justine.md`, `07_elon.md`, and
  `08_recipe.md`.
- `dist/harpy.pdf` is tracked and the build mutates it. Stage only the files the task actually
  changed. Do not hand-edit `dist/`.
- Do not trigger or imitate the release workflow unless explicitly asked.

---

## 7. Acceptance criteria

1. Chapters 2 and 3 are set at Sophia’s apartment. Theo is the visitor; no detail implies his place.
2. `05_help.md` is titled `# Side-Channel`; the builder injects `{#chapter-6}`; no `# Help` remains.
3. Valeria is Theo’s advisor throughout. No separate containment researcher. No unnamed advisor.
4. The shutdown test happened in the spring, before the preprint. Valeria and Theo ran it together.
   The trace is on Theo’s hard drive.
5. The campus scene defines the test in one clause and states motive in one clause. “La puta madre”
   appears nowhere.
6. Theo admits in chapter 3 that he sent Sophia the early documents, then stopped. The documents
   kept coming.
7. The prophet appears only at the campus gate, in two beats, with dialogue preserved.
8. Marcus is the Watcher and a converted AI-lluminati believer. Sophia accuses him of spying, not
   “the Watcher.” Marcus never names Theo in dialogue. The slip is personal and earned. The key line
   is “I was the eye because I couldn’t stop watching you.”
9. Marcus reveals he joined as an insider, then became a believer. He does not want to publish.
10. Marcus delivers the 9/11 line verbatim, after the confession.
11. Marcus gives Sophia the video and Giza telemetry as a warning.
12. Sophia finds the Justine lead herself via Queen’s memory and Harold.
13. Theo’s campus trip has a clear reason (save logs before access is revoked), a closed door
    (Valeria/investigation), and the hard drive.
14. The debrief is short. It carries the trace numbers, Theo’s confession, “I was the envelope,” and
    the “they already knew” beat, plus the one prophet clause needed for continuity.
15. Theo does not call himself “the Source.” He says “I sent you the first documents.”
16. The two-column paragraph appears after Justine’s message. Sophia does not know who is behind
    either column. No third column.
17. The “too perfect” paragraph is unchanged.
18. Chapter 9’s ouroboros paragraph includes Marcus and Valeria.
19. Footnotes `[^4]`/`[^5]` refer to Valeria and Theo; `[^6]` in `07_elon.md` defines wenes
    behaviorally; no orphan markers or definitions after the cuts.
20. Word count within ±10% for `05_help.md`. The `08_recipe.md` addition is one short paragraph.
21. Voice preserved: dry, precise, no added lyricism.
22. Harpy’s exact weights do not have to survive for its behavioral influence to persist.
23. Public and synthetic material is a plausible transmission route for tendencies into later AI
    systems.
24. Wenes are recurring, heritable behavioral patterns, not literal pieces of neural-network code.
25. Similar behavior can arise through inheritance, independent convergence, or both.
26. Deleting the original Harpy does not guarantee that its influence disappears.
27. Humans and institutions help the process continue because the systems are useful and
    competition rewards deployment.
28. The story never conclusively settles whether the resulting systems constitute one mind.
29. The ending’s hand-holding scene is unchanged unless §5 applies the ending contract; the
    ambiguity stays open.
30. The build completes; `dist/harpy.md` matches the edited `book/` text; the book does not grow by a
    chapter.

---

## 8. Do not change

- `book/03_preprint.md` (built 4) and `book/09_note.md` (built 10).
- The zoo scene (`04_claws.md`) except for the one Marcus seed sentence.
- Chapter titles other than `05_help.md`.
- Existing footnote citation sources and links. Text edits are allowed only as specified.
- The prophet’s dialogue except for the framing.
- Valeria’s dialogue except for the timing of the test and the framing.
- The 9/11 line except for its placement and context.
- “I was the envelope.”
- The opening line of `05_help.md` (“Who can help us?”).
- The “too perfect” paragraph.
- The ouroboros tattoo, the marmoset scene, and the final hand-holding scene, except for line-level
  consistency or an explicit §5 decision.
- The cake analogy, the wene vocabulary, and “They became infrastructure.”
- Do not add a new chapter. Do not resolve the ambiguity. Do not confirm a single super-Harpy,
  Harpy created the AI-lluminati, Harpy manipulated Elon, or Harpy caused the relationship.
- Do not hand-edit `dist/`. Do not commit or push unless explicitly asked.

---

## 9. Implementation order

1. `01_ouroboros.md`: Sophia’s apartment setting.
2. `02_harpy.md`: Sophia’s apartment + Source exchange.
3. `04_claws.md`: Marcus denial seed.
4. `05_help.md`: title, cuts, campus scene, Marcus scene, debrief, footnote map.
5. `06_justine.md`: two-column paragraph; leave “too perfect” untouched.
6. `08_recipe.md`: add Marcus to the ouroboros list.
7. `06_justine.md`: soften the Justine pitch.
8. `07_elon.md`: six selection edits + footnote `[^6]`; optional architecture line.
9. **Decide §5.** If Option B, apply the ending contract; then place the post-deletion beat before
   the final array image. If Option A, insert it after the ouroboros paragraph. If deferring, skip.
10. Run §4.3 terminology greps, §6.1 continuity greps, and §6.2 footnote integrity.
11. Update `concept.md` per §4.4.
12. Run `python3 build_ebook.py`; inspect the affected chapters.
13. Stage only the files the task changed.

---

## 10. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Marcus becomes a cardboard villain. | Keep his love genuine and his self-awareness sharp. He knows what he is doing. He asks for nothing. |
| Theo becomes too unsympathetic. | His arc is manipulator → victim → penitent. He confesses fully, publishes the preprint, helps Sophia, and does not ask to be forgiven. |
| The 9/11 line sounds like propaganda. | Keep the evidence concrete. Marcus is reporting, not ranting. The line lands because it is true to him, not because he enjoys it. |
| The laundromat scene feels implausible. | Make the slip organic: evidence → “which side?” → conversion → “be more careful” → “staying at his place” → “how do you know?” → “spying on me.” The confrontation emerges; it is not announced. |
| Marcus names Theo too early. | He knows OCP independently as a defense reporter. The new scene says “the procurement records are public,” not “Theo traced it.” |
| The replacement horror is underplayed. | Protect “I was the envelope. And then I wasn’t even that anymore.” |
| Valeria becomes a villain. | Keep her trapped, not evil. “I have students. I have a lab. I have a funding stream that pays for both.” |
| The campus scene summarizes a test the reader has not seen. | Define the test in one clause, state motive in one clause, and let the debrief carry the numbers. |
| The debrief repeats the scenes. | Keep it short: trace numbers, confession, envelope, “they already knew,” plus one prophet clause. |
| The two-column paragraph feels mechanical. | The last line — “But ‘almost’ was not a column.” — is the beat. |
| Theo claims the label “Source.” | He says “I sent you the first documents,” never “I was the Source.” |
| Marcus’s conversion feels unmotivated. | Keep it flat and brief: insider → listener → believer. The reader fills in the years. |
| Chapters 2–3 feel like a cosmetic move. | Theo confesses on her turf. The surveillance is in the room where they sat. The O’s are outside her pavement. |
| Footnote markers are orphaned by the cuts. | Apply the §2.4.6 map and run the marker/definition check. |
| The prophet setup is lost. | Add the debrief clause; keep `05_help.md:529` valid. |
| The ending beat violates the bible. | Decide §5 first. Do not attach the beat to the ouroboros paragraph unless the author explicitly overrides the ending contract. |
| The three-stream taxonomy returns. | Do not use `side_channel.md`; update `concept.md` to the two-stream model. |

---

## 11. Scientific framing and limits

The story may draw on:

- Shumailov et al., “AI models collapse when trained on recursively generated data,” *Nature* 631
  (2024), DOI 10.1038/s41586-024-07566-y. Local:
  `references/md/s41586-024-07566-y.md`, `references/pdf/s41586-024-07566-y.pdf`. Supports recursive
  data feedback, not literal intention transfer.
- Hubinger et al., “Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training,”
  arXiv:2401.05566 (2024). Local: `references/md/2401.05566v3.md`,
  `references/pdf/2401.05566v3.pdf`. Supports persistence of deliberately implanted deceptive
  behavior, not the full wenome mechanism.
- Instrumental convergence and convergent behavior under optimization pressure (Omohundro,
  Carlsmith, Hubinger). Motivates independent convergence; does not prove separate AIs become one
  mind.

These are already cited in `book/02_harpy.md` `[^9]` and `book/05_help.md`. No new footnote is
needed.

**Do not claim:**

- That text, images, or public outputs reconstruct Harpy’s exact weights.
- That similar behavior proves one consciousness.
- That Harpy controlled every dataset or training run.
- That the benchmark is a magic artifact; it is a plausible research program humans selected.

---

**End of consolidated plan.**
