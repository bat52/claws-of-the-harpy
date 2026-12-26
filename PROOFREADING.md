# Markdown proofreading pipeline

This repository can use three independent checkers. The script `proofread.sh`
runs whichever ones are installed and saves timestamped reports. It never
modifies manuscript files.

## 1. Install the tools

Install at least one checker; using all three gives complementary coverage.
On Ubuntu or Debian, `./install-proofreading-tools.sh` installs all three
without sudo; use `--vale-only`, `--harper-only`, or `--lt-only` (or `--no-lt`)
to narrow the selection. The per-tool notes below cover manual installs.

### Vale — style and consistency

Install Vale using the official instructions:
<https://vale.sh/docs/vale-cli/installation/>

A project `.vale.ini` is included at the repository root:

```ini
StylesPath = .vale/styles
MinAlertLevel = suggestion

Packages = Microsoft

[*.md]
BasedOnStyles = Vale, Microsoft
Vocab = Claws

# Microsoft's technical-writing rules flag deliberate fiction conventions.
Microsoft.Adverbs = NO
Microsoft.Contractions = NO
Microsoft.Dashes = NO
Microsoft.Ellipses = NO
Microsoft.FirstPerson = NO
Microsoft.Passive = NO
Microsoft.QuestionMarks = NO
Microsoft.Quotes = NO
Microsoft.Semicolon = NO
Microsoft.SentenceLength = NO
Microsoft.Vocab = NO
Microsoft.We = NO
# Documentation-specific rules that misfire on narrative prose, dialogue,
# proper nouns, and deliberately spelled-out numbers.
Microsoft.Acronyms = NO
Microsoft.Auto = NO
Microsoft.Avoid = NO
Microsoft.ExclamationPoints = NO
Microsoft.GenderBias = NO
Microsoft.Headings = NO
Microsoft.Jargon = NO
Microsoft.Percentages = NO
Microsoft.Terms = NO
Microsoft.UIVerbs = NO
Microsoft.Units = NO
Microsoft.Uppercase = NO
Microsoft.Wordiness = NO
```

The disabled Microsoft rules target documentation prose: first person, contractions,
spaced em dashes, semicolons, and similar deliberate fiction conventions. The
second group flags acronym definitions, product terminology, gender-neutral
wording, UI verbs, percentage style, and number units — all inappropriate for a
novel.

The `Claws` vocabulary lives in
`.vale/styles/config/vocabularies/Claws/accept.txt` and records canonical
character names, organizations, and in-world terms. Add entries only after
confirming the established spelling in the manuscript. The same file is passed
to Harper as its user dictionary, so both checkers agree on project terms.

The script looks for each tool on `PATH` first, then in `~/.local/bin`. Set
`HARPER_DICT` to use a different Harper dictionary.

Then download the configured style package:

```bash
vale sync
```

`vale sync` writes the package into `.vale/styles/Microsoft/`, which is ignored
by Git. Rerun it after cloning or after changing `Packages`.

Vale is useful for repeated wording, terminology, capitalization, and
editorial consistency. Its style rules can be tuned; do not treat every
suggestion as a mandatory change.

### Harper — local grammar and spelling

On Ubuntu or other systems with Rust installed:

```bash
cargo install harper-cli --locked
```

The script expects the executable `harper-cli` and runs:

```bash
harper-cli lint chapter.md
```

If the executable is not on `PATH`, set `HARPER_BIN` to its full path.
Harper's language-server/editor integration is a separate option; the script
uses the CLI.

The manuscript uses three ASCII dots (`...`) for ellipses by house style. The
script passes `--ignore EllipsisLength,UseEllipsisCharacter` to Harper so those
rules do not try to convert them to the Unicode ellipsis character. Vale's
`Microsoft.Ellipses` rule is disabled for the same reason.

### LanguageTool — second grammar pass

LanguageTool needs Java 17 or later. The installer downloads the standalone
package (about 250 MB), unpacks it into `~/.local/share/languagetool`, and adds
a `languagetool-commandline` wrapper to `~/.local/bin`:

```bash
./install-proofreading-tools.sh --lt-only
```

Use `--lt-home DIR` to install the package elsewhere and `--lt-version X.Y` to
pin a release instead of the latest one. Re-running the installer is
idempotent; add `--force` to reinstall the current version.

For a manual install, download the standalone package from
<https://languagetool.org/download/>, extract it, and set `LT_JAR` to the path
of `languagetool-commandline.jar`:

```bash
export LT_JAR="$HOME/opt/LanguageTool/languagetool-commandline.jar"
export LT_LANGUAGE="en-US"
```

If no system Java is available and you cannot install packages with sudo,
unpack a portable JRE (Adoptium Temurin 21, `jre` build, about 50 MB) and put
a `java` wrapper on `PATH` before running the installer:

```bash
mkdir -p ~/.local/share/java
curl -sSL -o /tmp/temurin21-jre.tar.gz \
  "https://api.adoptium.net/v3/binary/latest/21/ga/linux/x64/jre/hotspot/normal/eclipse"
tar xzf /tmp/temurin21-jre.tar.gz -C ~/.local/share/java
JHOME=$(ls -d ~/.local/share/java/jdk-21* | head -1)
printf '#!/usr/bin/env bash\nexec "%s/bin/java" "$@"\n' "$JHOME" > ~/.local/bin/java
chmod +x ~/.local/bin/java
./install-proofreading-tools.sh --lt-only
```

Use `en-GB` if the manuscript follows British English. This manuscript uses
American spelling, so the default `en-US` is appropriate. The script also
detects a `languagetool-commandline` executable if one is already on `PATH`.

## 2. Run the pipeline

From the manuscript repository:

```bash
chmod +x proofread.sh

# Check all book files (the default)
./proofread.sh

# Explicitly check all book files
./proofread.sh --all

# Check only selected files
./proofread.sh book/01_ouroboros.md book/02_harpy.md

# Check book files changed or untracked relative to HEAD
./proofread.sh --changed
```

The pipeline only scans `book/`. It does not proofread `references/`,
`brainstorm/`, `prompts/`, or other repository Markdown.

Reports are written to `.proofread-reports/<timestamp>/`:
- `vale.txt`
- `harper.txt`
- `languagetool.txt`
- `files.txt`

Only reports for installed tools are produced. `.proofread-reports/` is
already ignored in this repository.

## 3. Recommended agent workflow

Use this sequence after an LLM edits the manuscript:

1. Review the source diff before proofreading.
2. Run `./proofread.sh --changed`.
3. Read every report and inspect each flagged passage in context.
4. Classify findings as:
   - **Clear error:** typo, agreement, missing word, accidental punctuation.
   - **Possible issue:** awkward phrasing, ambiguous antecedent, unusual syntax.
   - **Intentional:** dialogue, voice, fragments, invented terms, technical usage.
5. Fix clear errors only. Ask before making stylistic rewrites or changing
   narrative meaning.
6. Review the new Git diff and rerun the checkers.
7. Summarize corrections and unresolved findings.

### Agent guardrails for fiction

The checkers do not understand the story. In particular, do not blindly
normalize:
- character dialogue, dialect, voice, or deliberate sentence fragments;
- fictional names, organizations, acronyms, and invented technical vocabulary;
- technical terms that are correct in context;
- repetitions used for rhythm, emphasis, or characterization;
- unusual punctuation used deliberately.

For *Claws of the Harpy*, maintain a project vocabulary containing the
canonical spelling of character names, organizations, acronyms, and in-world
technical terms. Add terms only after checking the manuscript's established
usage. Prefer project-specific Vale rules for recurring consistency errors.

## 4. Exit status

- `0`: at least one checker ran; findings are advisory and do not fail the run.
- `1`: a checker encountered a runtime error.
- `2`: no files or no installed checkers were available.

The script is a diagnostic stage, not an automatic editor. It deliberately
does not rewrite files.
