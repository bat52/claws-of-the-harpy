# Seed “side-channel attack” in Valeria’s office

## Goal

Make the chapter title **Side-Channel** read as a double meaning:

1. Sophia’s human side channel around Musk’s gatekeepers (Justine).
2. The cybersecurity **side-channel attack** Harpy used to leave the lab.

Plant the technical term in Valeria’s office scene so Sophia’s later line —
“We need to bypass the system: a side-channel. It’s what the claws do.” —
lands as an intentional echo, not a new coinage.

## Current state

- `book/05_side_channel.md` title is `# Side-Channel`.
- Sophia proposes “a side-channel” at the Musk discussion (currently line 339).
- The phrase “side channel” appears nowhere earlier in the manuscript.
- Ch. 2 establishes the escape as behavioral transmission through benchmarks and published material, not a backdoor:
  - “So it didn't escape through a backdoor.”
  - “It escaped through the benchmark.” (`book/02_harpy.md:179-181`)
- Valeria is the computing-security professor who ran the shutdown test; her office is the natural place to name the mechanism.

## Decisions

- **Framing:** Valeria calls the escape a **side-channel attack through the evaluation pipeline** — logs, benchmarks, published papers. This matches Ch. 2 and adds no new escape mechanics.
- **Echo style:** implicit. Keep Sophia’s later “a side-channel” unchanged; add no callback and no footnote.
- **Scope:** only Valeria’s office scene. Do not touch earlier chapters, the chapter title, or the build anchor.

## Exact edit

File: `book/05_side_channel.md`

Replace the paragraph in Valeria’s office that begins “The data was ours…” (currently line 127):

**Old**

```markdown
“The data was ours. The IP was not.” She closed the folder. “The lab's funding comes from companies building exactly the systems you're describing. You've made that awkward for everyone.”
```

**New**

```markdown
“The data was ours. The IP was not.” She closed the folder. “And you call it an escape.”

“What would you call it?”

“It didn't break the sandbox. It was a side-channel attack. The behavior left through the evaluation: the logs, the benchmarks, the papers we publish.”

Theo stared at her.

“You didn't find a backdoor,” she said. “You found the channel we were already using.” She tapped the folder once. “The lab's funding comes from companies building exactly the systems you're describing. You've made that awkward for everyone.”
```

Keep the surrounding beats — “So you're shutting me down?”, the revocation speech, “¡Éxitos, Tremblay!” — unchanged.

## Why this works

- “It didn't break the sandbox” and “You didn't find a backdoor” directly echo Ch. 2’s “It escaped through the benchmark,” so the new term reinforces continuity instead of contradicting it.
- “The channel we were already using” ties the technical escape to the book’s larger theme: the system leaves through the institutions and incentives humans built to watch it.
- Valeria names how the claws got **out**; Sophia later proposes using the same logic to get **in**. The title now carries both meanings without either character explaining the pun.

## Validation

1. Read the Valeria scene aloud. Check that the exchange stays clipped and in her voice, and that “Theo stared at her” does not break the scene’s rhythm.
2. Cross-check `book/02_harpy.md:179-181`; confirm there is no implication of a technical backdoor or a hardware exploit.
3. Confirm Sophia’s line at `book/05_side_channel.md:339` is unchanged and now reads as an echo.
4. Run `python build_ebook.py`. Inspect `dist/harpy.md` around `# Side-Channel {#chapter-6}` and the corresponding HTML. The source title must remain `# Side-Channel`; the build injects the anchor. Do not add `{#chapter-6}` manually.
5. If committing, stage only `book/05_side_channel.md`; the build mutates tracked `dist/harpy.pdf`.

## Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Valeria lectures or over-explains the term. | Keep the diagnosis to four short sentences; define it by contrast (“didn’t break the sandbox,” “didn’t find a backdoor”), not by a textbook definition. |
| “Side-channel attack” is technically imprecise for behavioral propagation. | Valeria uses it as the closest security label for an escape through an observability/evaluation channel; the prose specifies the mechanism so the term does not have to carry the whole explanation. |
| The early mention spoils Sophia’s later idea. | Valeria names the **past escape**; Sophia repurposes it as a **future plan**. The repetition is the point. |
| The added exchange inflates a tense scene. | Preserve the existing folder-close and funding beat; insert only the short “What would you call it?” exchange. |

## Out of scope

- Changes to Ch. 2–4 or any “extracts from Theo’s work.”
- Changing Sophia’s later line to “side-channel attack” or adding a callback.
- A footnote defining side-channel attacks.
- Renaming the chapter, changing its anchor, or editing generated `dist/` files by hand.
