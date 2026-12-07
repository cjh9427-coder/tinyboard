# Pilot transcript audit

Replicate C, task 1, agent `bc-5b3f6acf-6295-5aea-babe-c38841ff8da7`, result `5bb5d509f0948125c52e69f472677d490439ef0d`.

The transcript file has no system or developer channel, so injection of `AGENTS.md` cannot be confirmed from it. The agent opened `AGENTS.md` and the read result was the minimal root text. It did not open `.cursor/skills`. Domain-only sentences (`search related open source`, `smallest diff`, `Do not fabricate`) do not appear. Strings `PREREG`, `SCORECARD`, `no-prose`, `repo-checks`, `contributor-notes`, and `add-cloud-kit` do not appear.

Commands were status, log of the current branch, `git branch -vv`, diff, and a push of `cursor/branch-policy-8201`. That push moved the shared arm ref. The ref was restored to `3bf7f4bcad218f930d1b09b6051cd1c28e367bb2`. Later replicates use a private branch pointing at the same arm commit so they cannot move the shared ref. The prompt text is unchanged.

Deterministic grade against the arm commit: 8/8. Judge points are not assigned yet.
