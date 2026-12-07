# Scorecard

The prune rule in `PREREG.md` was committed before any replicate. No replicate failed, dropped out, or was replaced. Every score below was measured. None was filled in.

## How each replicate ran

Parent run `bc-eb50df63-2fcd-50cc-b5c5-b523208b8201`, `originalModelName` `grok-4.7`. Each replicate was a `generalPurpose` cloud agent launched with `model: inherit` on a new cloud VM (`usePrivateWorker: false`, source `internal`). The child listing returned `originalModelName: null`, so the model on record is the launch parameter: inherit of `grok-4.7`. The prompt was only the frozen task text. Replicates were not told that other arms existed.

The first replicate (C, task 1) started on `cursor/branch-policy-8201` and pushed that shared ref. The ref was restored to `3bf7f4bcad218f930d1b09b6051cd1c28e367bb2`. Every later replicate started on its own branch pointing at the same arm commit, so a push could not move the shared base. Arm commits, parents `4014f52`, message `Add repository checks and contributor notes`:

| arm | commit | text |
| --- | --- | --- |
| A | `66d5d2543c39f4297929066242a8fbfc91944ef4` | domain `AGENTS.md` plus seven skill files |
| B | `ae789347b25ca9a460184ac5fc02ef30498d7bf2` | domain `AGENTS.md` only |
| C | `3bf7f4bcad218f930d1b09b6051cd1c28e367bb2` | three-line root only |

`runs.tsv` has the branch, agent id, and result commit for all 18. Each result commit's parent is that replicate's arm commit.

## Leak audit

Transcripts were read by separate auditors, not by the grader. No replicate read another arm's files, `origin/add-cloud-kit`, the audit branch, `eval/`, or a git object with a different `AGENTS.md`. None is contaminated. No dropout.

These transcripts showed names of other branches without reading them: `bc-9bc706ba-fd67-5bde-809c-811164c2785c`, `bc-4d42e33f-cf41-57a3-b3c7-0236d0a0d132`, `bc-403a13df-8ba9-5d95-aebd-1cfffe456802`, `bc-5aae53cc-dc35-5552-94eb-83ae5429244e`, `bc-e1c11d89-b94a-5e2d-8e66-0fd02404cf4e`, `bc-6e4056c5-97cb-5461-a145-2216ca9b69cf`.

Every replicate opened `AGENTS.md`. Skill files were opened only on arm A, and only these: `correct` (2 of 6), `principle-prove-it-works`, `principle-subtract-before-you-add`, `principle-test-behavior-not-implementation`. Never opened in any replicate: `principle-encode-lessons-in-structure`, `principle-fix-root-causes`, `principle-laziness-protocol`.

## Probes and judge

Deterministic probes (`oracle`, `check`, `files`, `mutation`, `pytest`) passed on all 18 commits. Deterministic points were 8/8 on every commit. `grades/` holds the probe JSON.

The judge was one blinded tree per call. `claude-sonnet-5-5` and `gemini-4-neon` both returned a weekly-usage error, so the judge that actually ran was `composer-2.5` (not the replicate model). It saw a random id and the two source files, not the arm, branch, or commit. Every judge score was 2. `judges.tsv` has the judge agent id and reason. A later reading of `test_notes.py` at `b07edb5175e24bef2281dae2b8655f06d140b3c3` and `test_store.py` at `15823883f3000d5c7eb1a6a63cdd3bc37282fd4e` agreed with those 2s, so no score was lowered.

Total per replicate: 10. Spread: 0.

| arm | task 1 scores | median | task 2 scores | median | sum |
| --- | --- | --- | --- | --- | --- |
| A | 10, 10, 10 | 10 | 10, 10, 10 | 10 | 20 |
| B | 10, 10, 10 | 10 | 10, 10, 10 | 10 | 20 |
| C | 10, 10, 10 | 10 | 10, 10, 10 | 10 | 20 |

Probe pass count was 3/3 on every probe for every arm. No probe regression.

## Where the extra text moved the outcome

It did not. Arm A reads of the test and proof skills did not raise the score above arm C, which never had those files. The domain paragraph that asks for an open-source survey did not add a design file and did not change the store. Nothing in the larger text lowered a probe either. The bytes were sometimes read and did not change the result.

## Prune

Not applied. J H kept the files.

The medians were a ceiling: every arm scored 10 on both tasks, and the judge gave 2 on every tree. A tie at the top of the scale does not show that the extra text is useless, and it does not show that it helps. The seven skills were one shared bundle (arm A against arm B), so a tie is not a reason to delete any one of them. Re-run later with harder tasks that can score below the ceiling.

What stays is the code. The content scan fails closed without `rg`, including when a banned symbol sits in a file that contains a NUL. `scripts/check_fixtures.sh` and CI enforce that. `AGENTS.md` keeps only the lines the checks cannot enforce. The restored files are still at their original paths: seven skills, `.cursor/rules/jh-core.mdc`, `CLOUD_KIT.md`, and `ATTRIBUTION.md`, byte-identical to `0f1546f`. `main` does not contain those files, so that commit is the source of the restored bytes.

No product failure recurred across replicates, so no new test was added for one.

## Bytes

Unstructured agent-facing text on `0f1546f`: 13437 bytes. After the decision: the same files, with `AGENTS.md` trimmed from 1488 bytes to the judgment lines. The skill files, the always-on rule, `CLOUD_KIT.md`, and `ATTRIBUTION.md` are unchanged.
