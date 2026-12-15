# Contributing to The Tomorrow Test

A useful contribution changes a tutor's next move in a way another reader can inspect. A failed interaction, a stronger counterexample, a source correction or a more accessible explanation can be as valuable as a new feature.

## Where to edit

| Change | Source |
| --- | --- |
| Tutoring behavior shared by both skills | [General SKILL.md](skills/general-learning/SKILL.md), between `core:start` and `core:end` |
| Psychology routes and inference safeguards | [Psychology SKILL.md](skills/psyc-learning/SKILL.md), outside the shared markers |
| Research support or limits | [Evidence map](skills/general-learning/references/learning-science-principles.md) or the relevant psychology reference |
| Observable example or failure case | [Examples](examples/) or [evaluation cases](evals/README.md) |

The builder copies the general core into the psychology skill, then removes YAML, builder markers and the file-only resource sections from both standalone prompts. Keep required instructions in the portable body. Edit the source before regenerating [learning.md](learning.md) and [psyc-learning.md](psyc-learning.md). Changes made directly to the exports or the psychology copy of the core will be overwritten.

Keep the two-field frontmatter format used here. Use a single JSON-compatible quoted line for the description. This project convention allows dependency-free checks. The full [Agent Skills specification](https://agentskills.io/specification) permits other fields and formats.

## Make a change

Use Python 3.10 or newer. No third-party packages or API keys are needed.

```sh
git switch -c improve-tutor
python3 tools/build.py
python3 tools/build.py --check
python3 -m unittest discover -s tools -p 'test_*.py'
git diff --check
git diff
```

The checks cover file structure, prompt consistency and local Markdown paths. They do not exercise a live model, verify external sources or measure learning. Run at least one relevant [behavior case](evals/README.md) in a fresh conversation and include the observed response or a synthetic reproduction with its status clearly marked. Check both skills after changing shared behavior.

## Evidence standard

1. State the problem in terms of a learner's action. What could a student still fail to do after a polished answer?
2. Provide a concrete before-and-after case and an observable failure condition. Explain what happens if the person is a novice, requests a direct explanation or needs to stop.
3. For empirical claims, cite a traceable primary study, review or meta-analysis. Identify the task, comparison, delay and relevant limits. Use a DOI or stable link and the page or figure when reporting numbers. Check for corrections.
4. Label extrapolations, local defaults and hypotheses. Prefer narrow claims. A tutoring transcript cannot establish a causal learning gain.
5. Protect privacy. Use original or synthetic examples. Leave out private chat logs, student work, identifiers, exam keys and material you lack permission to redistribute. Keep evaluation answers separate from tutoring prompts.

## Pull request or issue

Include the learner's goal, the smallest reproducing input, what happened, the preferred tutor move and how a reader could tell whether it helped. For model behavior include the host, model and date when available, any prior hints, and whether the case was scripted or observed. For evidence changes include the exact claim the source supports.

By submitting a contribution, you agree that your original contribution can be distributed under this project's [MIT license](LICENSE).
