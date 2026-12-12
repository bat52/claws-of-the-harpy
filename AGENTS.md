# AGENTS.md

Agent guide for **Claws of the Harpy**, a near-future techno-thriller novel by Marco Merlin.
This file is the canonical entry point for coding and writing agents. It maps the repository,
states which sources are authoritative, and records the build and editorial invariants.

---

## 1. What this repository is

A Markdown manuscript plus a Python ebook build. There is no application runtime, no test
suite, and no linter. The deliverables are prose chapters and the generated ebook artifacts.

- Manuscript: `book/*.md` (Markdown, footnote syntax, occasional tables).
- Canonical story bible: `brainstorm/concept.md`.
- Factual grounding: third-party papers and sources are archived privately in
  `bat52/harpy-copyright-references`. The public repo keeps only the original compilations
  (`references/md/terafab.md`, `references/md/semiconductor_manufacturing_space.md`) and
  public-domain texts (`references/md/plato_phaedrus_jowett.txt`).
- Build: `build_ebook.py` produces Markdown, HTML, PDF, EPUB, and optionally Kindle files.
- Versioning: Git. The project is hosted on GitHub at <https://github.com/bat52/claws-of-the-harpy>
  (remote `origin`, branch `main`).
- CI: `.github/workflows/publish-book.yml` builds and publishes a prerelease on every push to `main`.

---

## 2. Repository map

```text
harpy/
├── AGENTS.md                  Canonical agent instructions (this file)
├── README.md                  Public landing page and reading order
├── CONTRIBUTING.md            Scope, PR process, and contribution license
├── CODE_OF_CONDUCT.md         Contributor Covenant 2.1
├── CHANGELOG.md               Release history, written as Harpy's logs
├── LINEAGE.md                 Fork registry and wene taxonomy
├── book/                      Manuscript chapters, one file per chapter
│   ├── 00_intro.md            Dedication + fiction disclaimer (no narrative)
│   ├── 01_ouroboros.md        Theo/Sophia dating; the tattoo; the deception
│   ├── 02_harpy.md            Origin of the harness/model loop and the seduction plot
│   ├── 03_preprint.md         Giza attack; Theo publishes the preprint; loses PhD
│   ├── 04_claws.md            Breakup aftermath; zoo; escalation ladder; "super-Harpy"
│   ├── 05_side_channel.md     Valeria, Marcus, drone pilot; all rational channels fail
│   ├── 06_justine.md          Reaching Justine Musk; her motives; tightening noose
│   ├── 07_full_throttle.md    Cybercab conversation; Deep Thought; swarm/fab ladder
│   ├── 08_recipe.md           Transcript contradiction; patent trail; optical aperture; ending
│   └── 09_note.md             Author's note (included in the build after chapter 8)
├── brainstorm/                Bible, critique, and design notes
│   ├── concept.md             PROJECT BIBLE — canonical; read before plot changes
│   ├── critique.md            Live editorial notes + closed decisions (do not re-open)
│   ├── recipe_notes.md        Final-chapter state + residual work (replaces old ending notes)
│   ├── claws_harpy_revision_plan.md  Behavioral-inheritance revision plan (remaining work)
│   ├── ai_scenarios.md        AI takeover scenario notes
│   ├── chronology.md          Chronology notes
│   └── ucronie.md             Alternate-history notes
├── references/
│   └── md/                    Public-domain texts and original compilations only;
│                              third-party material is archived privately and gitignored
├── prompts/                   One-off revision prompts; historical, not canon
├── .kilo/plans/               Tracked historical session plans; not canon
├── .github/workflows/         Book build/publish workflow
├── build_ebook.py             Ebook builder
├── cover.jpeg                 Cover image used by all formats; excluded from the CC license
├── dist/                      Generated artifacts (see build section)
├── requirements.txt           pip dependency list
├── LICENSE                    CC BY-NC 4.0 (text only; see NOTICE)
└── LICENSE-CODE               AGPL-3.0-or-later for build/proofreading tools
```

`dist/` is generated and ignored; no build artifacts are tracked in git.

---

## 3. Source-of-truth order

When sources disagree, resolve in this order:

1. **`brainstorm/concept.md`** — the project bible. In particular, the sections
   "Revision decisions (critique pass)", "The ending: indistinguishability, not victory",
   and "Drafting constraints" override older design notes. The story invariants — ambiguity
   ledger, terminology, no-single-mind rule, and ending contract — live there; consult that file
   instead of expecting a copy in this guide.
2. **Current manuscript in `book/`** — the prose is the artifact. It may lag the bible, but do not
   silently rewrite established events to match the bible; flag the conflict or make the requested
   change explicit.
3. **`brainstorm/critique.md`** — live editorial friction points and the "Closed / do not re-open"
   list. Check this before proposing structural changes.
4. **Other `brainstorm/` files** — design material. Useful, but some are superseded.
   `recipe_notes.md` records the current final chapter's state and its remaining work.
5. **`references/`** — local, gitignored factual grounding. Third-party papers and source PDFs
   live in the private archive `bat52/harpy-copyright-references`; the public repo keeps only
   original compilations and public-domain texts. Real-world claims cited in the book should be
   traceable there or to another verifiable public source. Do not invent citations.
6. **`prompts/` and `.kilo/plans/`** — historical instructions and session plans. Not canon.

---

## 4. Prose conventions

- Tone: scientifically literate, technologically plausible, darkly funny, absurd without fantasy,
  occasionally paranoid, occasionally genuinely frightening.
- The comedy comes from rational people making locally rational decisions that produce an insane
  outcome. Do not turn the antagonist into a cackling villain.
- Preserve the POV already used in a chapter. `02_harpy.md` is narrated in third person close in the
  manuscript even though the bible describes it as Theo's origin; do not convert POV unprompted.
- Prefer substantial, interconnected paragraphs with dialogue embedded in action and description.
  Avoid choppy single-line exchanges unless the break is dramatically necessary.
- Replace passive placeholders ("a beat", "silence hung between them") with concrete sensory detail,
  body language, or environmental cues.
- Avoid vague dismissiveness ("weak", "pathetic"). Make judgments specific.
- Keep narration grounded in what the POV character can perceive. Do not explain off-screen events
  the character has no access to.
- Preserve existing line-level voice. Make the smallest edit that satisfies the request; do not
  rewrite whole chapters unless asked.

### Dialogue: voice, friction, and provocation

Dialogue should sound like people with incompatible incentives, egos, blind spots, and private
agendas — not like polite representatives taking turns explaining the plot.

- Make voices distinct. A line should be recognizable as belonging to its speaker through
  vocabulary, rhythm, humor, evasions, confidence, and what the character refuses to say.
- Allow characters to be rude, vulgar, arrogant, hypocritical, politically incorrect, or simply
  unpleasant when that behavior fits their established character and the scene. Do not sanitize
  a character merely to make the exchange agreeable.
- Make provocation do work. It should expose hypocrisy, puncture status, reveal insecurity,
  change the balance of a conversation, or force a decision. Shock value by itself is not wit.
- Use humor as a weapon and a defense. Favor deadpan absurdity, unexpected logical turns,
  uncomfortable observations, cynical bluntness, and jokes that reveal more than the speaker
  intended. The tonal reference points are Douglas Adams, Chuck Palahniuk, and Charles Bukowski
  as broad ingredients, not voices to imitate.
- Do not make every character equally witty. Humor belongs to particular minds and may fail,
  misfire, or be misunderstood. A joke can also be the wrong response to a frightening event.
- Prefer subtext over explanation. Let characters interrupt, dodge questions, change the subject,
  answer a different question, talk past one another, or use a joke to avoid admitting something.
- Avoid dialogue that exists only to deliver research, summarize previous scenes, or state the
  novel's thesis. Put technical exposition under pressure: disagreement, practical consequences,
  competing interpretations, or a character's attempt to persuade someone.
- Let the conversation alter the scene. A good exchange changes what someone knows, wants, risks,
  or is willing to do. If removing a line changes nothing, question whether it belongs.
- Keep abrasive language specific. A precise insult can reveal character; generic name-calling
  usually makes the speaker sound less intelligent than intended.
- Do not force punchlines into moments that need fear, grief, intimacy, or silence. Contrast is
  useful; constant wisecracking is not.

### Markdown mechanics

- The first `# ` heading is the chapter title. The build injects `{#chapter-N}` automatically.
- Footnotes use `[^id]` in text and `[^id]: text` definitions. The build normalizes definitions.
- Tables, fenced code blocks, and blockquotes are supported by the Markdown extensions.
- Chapter epigraphs and the dedication use Markdown hard line breaks. Keep the two trailing spaces
  at the end of each line so GitHub and the ebook build preserve the intended line endings.
- `book/00_intro.md` intentionally has no top-level title before the dedication; its first `# `
  heading is `# Disclaimer`. Do not "fix" this without an explicit request.
- `book/09_note.md` is not in `CHAPTER_SEQUENCE`; the builder appends non-sequence files
  alphabetically after the ordered chapters, so the author's note currently appears last in builds.

---

## 5. Build and validation

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Build all formats:

```bash
python build_ebook.py
```

With Kindle output (requires Calibre's `ebook-convert`):

```bash
python build_ebook.py --kindle
```

Outputs:

- `dist/harpy.md`
- `dist/harpy.html`
- `dist/harpy.pdf`
- `dist/harpy.epub`
- `dist/harpy.azw3` / `dist/harpy.mobi` when `--kindle` succeeds

Validation for this repo:

- Prose changes: run the build and inspect `dist/harpy.md` or `dist/harpy.html` for the affected
  chapter. There is no mandatory prose linter or test suite; the optional checkers described in
  `PROOFREADING.md` are advisory.
- Build-script changes: `python -m py_compile build_ebook.py`, then run the build.
- `build_ebook.py` auto-installs missing packages with `pip install --break-system-packages` on
  import. Prefer installing requirements first to avoid that side effect.
- The build writes generated files under `dist/` (ignored); stage only source files.
- CI rebuilds on push to `main` and publishes a prerelease. Do not trigger or imitate the release
  workflow unless explicitly asked.

### Proofreading

`proofread.sh` runs Vale, Harper, and LanguageTool when installed. It writes reports to
`.proofread-reports/` and never edits the manuscript. See `PROOFREADING.md` for setup and for the
fiction-specific guardrails. The project Vale vocabulary is
`.vale/styles/config/vocabularies/Claws/accept.txt`; add terms only after confirming their
established spelling in the manuscript.

### Adding or reordering chapters

`CHAPTER_SEQUENCE` in `build_ebook.py` controls order. Any `book/*.md` not listed is still included,
appended alphabetically. If a new chapter must appear in a specific position, update
`CHAPTER_SEQUENCE` in the same change.

---

## 6. Agent compatibility

`AGENTS.md` is the single canonical instruction file and every supported tool reads it directly.
Do not create per-tool copies of these rules.

| Target | Entry point |
| --- | --- |
| Claude Code | `AGENTS.md` |
| Kilo | `AGENTS.md` (plus `.kilo/` project config) |
| opencode | `AGENTS.md` |
| pi | `AGENTS.md` |
| Codex / Cursor | `AGENTS.md` |
| Gemini CLI | `AGENTS.md` |
| GitHub Copilot | `AGENTS.md` |

If a tool does not auto-discover `AGENTS.md`, open it explicitly at the start of the session.

---

## 7. Working agreement

- Read this file, the relevant `brainstorm/concept.md` sections, and the full target chapter before
  editing prose.
- Check `brainstorm/critique.md` before proposing structural or thematic changes.
- Do not add citations, dates, or technical claims without a real source. Prefer the private
  archive `bat52/harpy-copyright-references` and verify against the source documents when
  precision matters.
- Do not commit, push, or open a PR unless explicitly asked.
- Do not edit generated `dist/` artifacts by hand. Rebuild them from source when requested.
- When a requested change conflicts with a story invariant, state the conflict and implement only
  what the user actually asked for.
