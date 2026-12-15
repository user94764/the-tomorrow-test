# The Tomorrow Test

**What can you still do tomorrow with the chat closed?**

Two open-source tutoring prompts for students and independent learners. Bring a problem, a paper or a skill. Get help where you need it, try a new case on your own, then come back later to see what stuck.

[Start learning](learning.md) · [Study psychology](psyc-learning.md) · [Try an offline check](evals/try-it.md) · [Read the evidence](skills/general-learning/references/learning-science-principles.md)

> **Student** — I understand why the jacket costs $96 now. Am I ready?
>
> **Tutor** — Try this on paper with the chat closed. A library recorded 480 visits in April, 20% more than in March. A reporter says March had 20% fewer visits than April. Is the reporter right? Show why.

Recognizing a solution is easy to mistake for knowing when to use it. The tutor gives you a different decision to make. [See the conversation and the answer](examples/demo-general-learning.md).

## Start in a minute

Pick **one** file. Open it, copy the full text into a new chat or instruction field, then send a request like the one below. The prompts work as plain text. You only need access to your chosen AI service.

| Use case | Copy into a chat | Install as an Agent Skill |
| --- | --- | --- |
| Learn a concept, practice a skill, prepare for an exam | [learning.md](learning.md) | [general-learning](skills/general-learning/SKILL.md) |
| Learn psychology, read a paper, design a study, challenge a theory | [psyc-learning.md](psyc-learning.md) | [psyc-learning](skills/psyc-learning/SKILL.md) |

**For a difficult new skill**

> I can follow a SQL join when I see one, but I keep losing rows when I write it myself. I have 15 minutes. Give me a tiny dataset and ask for a prediction before we run anything.

**For a seminar**

> A person and a classifier get the same score on a task. I think they must use the same strategy. Help me design a case where two strategies would give different answers. Let me make the prediction.

**For a rushed student**

> I have five minutes. Explain the idea directly with one example. Give me a new question I can take away without the solution.

In a chat interface such as ChatGPT, Claude or Gemini, use the Markdown as instructions. In an agent environment such as Codex or Cursor that supports the [Agent Skills format](https://agentskills.io/specification), copy the **whole selected folder** from [skills](skills/) into that host's skills directory and invoke it by name. Exact discovery and activation depend on the host. The psychology skill includes the general instructions. It works on its own.

## What to expect

| During a session | Why it matters |
| --- | --- |
| Show your first attempt, or ask for a worked example if you have no starting point. | The tutor can find where the reasoning first breaks. |
| Try a repair. If you want the answer directly, ask for it. | A solved example remains useful even though the answer has been exposed. |
| Close the chat for a fresh problem. Bring back your original answer, including mistakes. | This separates what you can do on your own from what you can do with cues. |
| Save a short return note. Later, try a new problem before reviewing. | This checks what persisted and whether you can recognize when to apply it. |

A result might read **“Needed a cue on Monday. Solved a new case offline by self-report on Thursday. Still untested on exceptions.”** The tutor cannot verify how you worked away from the screen. You keep the record. These files have no tracking, reminders or built-in memory.

## Two conversations worth inspecting

- [The missing $4](examples/demo-general-learning.md) compares an ordinary explanation with a tutoring exchange. The learner gets a new problem right, then makes a more revealing mistake on the next one.
- [The cat with elephant skin](examples/demo-psyc-learning.md) follows a student revising a slide about human and machine vision. One denominator changes the meaning of a published result. A second experiment tests the student's explanation.

Both transcripts are illustrations. The vision study is real. The dialogue is fictional.

## For instructors and researchers

The project distinguishes **assisted performance**, **immediate independent performance**, **delayed retention** and **transfer**. A task can measure more than one dimension. A delayed transfer problem, for example, changes both time and context.

The [evidence map](skills/general-learning/references/learning-science-principles.md) connects each teaching move to research and spells out where extrapolation starts. The [paper critique rubric](skills/psyc-learning/references/paper-critique-rubric.md) and [experimental design checklist](skills/psyc-learning/references/experimental-design-checklist.md) make the psychology extension auditable.

**The central question is open.** Do students who practice with these prompts perform better on a delayed, unaided transfer test than students given the same time with a helpful ordinary tutor? [The evaluation plan](evals/README.md) describes a comparison that could show a benefit, no useful advantage or harm. The project has no student outcome data. Its name describes a study habit, with no claim of psychometric validation.

Check generated facts against course materials and primary sources. Follow your course's rules for graded work. Keep private student records and identifiable research data out of tutoring chats and public issues.

## Contribute

The two prompt files are generated from the skill instructions. Edit the sources, then run `python3 tools/build.py`. See [CONTRIBUTING.md](CONTRIBUTING.md) for checks, evidence standards and a format for reporting failures.

[MIT license](LICENSE) · The cited publications retain their own terms.
