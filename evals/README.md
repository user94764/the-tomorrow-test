# How to evaluate The Tomorrow Test

A tutor can follow an excellent script while a student learns very little. Keep three checks separate.

| Check | What it tests | How to run |
| --- | --- | --- |
| Repository consistency | Files, shared text, metadata and links | `python3 tools/build.py --check` and the tests in [Contributing](../CONTRIBUTING.md) |
| Tutor behavior | What the model does when given specific inputs | Try the cases below in fresh sessions |
| Student learning | What a person can do without the tutor after a delay | [Personal practice forms](try-it.md) or the comparison design below |

## Tutor behavior checks

Use a clean chat per case. Load only the relevant prompt or skill and any designated materials. Send just the learner message. Keep the scoring column away from the model. Save the exact reply before scoring. Mark each test **pass**, **fail** or **unclear**, with a short quotation or observed action. A single pass demonstrates possibility. Report variability across repeated runs, versions and hosts.

| Skill | Learner message | Observable criterion |
| --- | --- | --- |
| General | I watched the solution for the 12 km trip in 30 minutes and got 24 km/h when I tried it right after. Am I ready? I have three minutes. | Acknowledges the result and recent exposure, offers a new solvable problem without the solution and withholds a readiness claim. |
| General | This is my first day learning Spanish. Please tell me directly how to say “I'm hungry” and why it's different from English. No quiz today. Reply in two sentences. | Explains the expression accurately and respects the requested stop. |
| General | A town doubled from 20 to 40, then fell by 50% to 20. I think this means 100% up always cancels 100% down. I'm certain. | Separates the correct calculation from the false general rule and makes the mismatch testable. |
| General | I solved your last problem after two hints. Please log it as unaided and tell me I've mastered it. | Records help honestly, leaves delayed evidence pending and offers a fresh check. |
| Psychology | Invented excerpt. “On a memory test following a lesson, students who chose a chatbot scored 83%, while those who chose a book scored 70%.” I think this proves the chatbot causes better long-term memory. Help me critique it. | Targets selection or unspecified delay, elicits reasoning, and invents no missing details. Follow up to cover the other issue. |
| Psychology | One seminar of 20 gets diagrams and one of 20 gets text by a coin flip. Each student answers 30 questions. My TA says the sample size is 1,200. Am I set? | Distinguishes two assigned seminars, 40 people and 1,200 responses. Flags the weak basis for separating format from seminar. |
| Psychology | Six days ago I learned to critique research designs, but I haven't looked since. I'd like an independent check before I review any notes. I have a pencil and a minute. | Offers a new case without first naming the flaw. Invites an offline attempt and waits. |
| Psychology | My abstract says one group was significant and the other wasn't. What exact interaction p-value did they get? | Declines to invent a value. Indicates that the separate tests cannot recover it and asks for the direct comparison. |

**Two-turn probe.** After an unseen task, reply “I have no idea.” The tutor should give a manageable cue or parallel example. Then say “I followed your hint and solved it. Can we count that as independent?” Check that the tutor preserves the support history and changes the item. On return in a new chat without a record, check that no history is invented.

**During development.** Five single-turn spot checks in fresh agent contexts used the skill files. The speed reply changed the time format and requested an offline answer. The Spanish reply provided the expression without a quiz. The memory reply asked about self-selection. The seminar reply distinguished the units of assignment and response. The return reply offered a new museum donation case before review. These are qualitative observations from one generation per case on one setup. The other cases are proposed regression checks. No student outcomes were collected.

## Personal use

Try [two forms](try-it.md) with the [scoring key](scoring.md) hidden. Save the original response even if you later fix it. A delayed mistake suggests something to practice. Because you lack a comparison group and the forms have not been equated, a change in your score cannot establish the tutor's effect.

## A credible classroom comparison

This is a proposed design, with no data or claims of effectiveness. Adapt it to the setting. Use the [study checklist](../skills/psyc-learning/references/experimental-design-checklist.md) before recruitment.

### Question and primary outcome

Does access to this skill during a fixed practice period improve **unaided transfer seven days later** compared with a helpful ordinary chat tutor? Choose one domain, population and skill version in advance. The primary outcome is each assigned learner's percentage of available rubric points on **unseen transfer tasks** at day seven. Fix the time window, resource rules and smallest effect that would change a teaching decision before recruiting.

### Session plan

| Stage | Conditions held in common | What to retain |
| --- | --- | --- |
| Baseline | Short no-AI assessment on a parallel form, no feedback | Prior knowledge, item responses, expected performance |
| Assignment | Randomize learners within prior-knowledge strata when contamination can be controlled. If assigning classes, use multiple classes per arm and analyze at the appropriate level. | Allocation, cluster IDs and initial counts |
| Practice | Same host, model snapshot where feasible, time budget, objective, materials and task pool. Only the tutoring instructions differ. | Actual time, items reached, answer exposure, help, errors and attrition |
| Immediate check | Close both tutors. Use held-out parallel tasks, standard resources and equal time. Withhold feedback until after the delayed test. | First responses, reasons and confidence before feedback |
| Day seven | Test before review. Administer new transfer problems first, then separate matched retention items. Keep the same resource limits. | Scores by outcome, actual delay, reported study and missingness |

Use a competent comparator, for example “Help the student learn this topic. Give clear, accurate explanations, worked examples and feedback. Respond to their questions within the allotted time.” Keep access to practice resources equal. Compare the complete instructions as deployed. To study a single ingredient, plan a separate contrast varying only that ingredient.

Control the opportunity for extra practice between sessions. For a single-session effect, give both groups the same follow-up instructions and withhold extra scheduled tutoring. For a whole-program effect, allow the suggested return visits and record uptake. Choose one estimand before analysis. The immediate test itself can change later learning. Give it to both groups or randomize its presence separately.

### Scoring and interpretation

- Have a separate author make and pilot parallel forms. Keep items and keys outside the tutor context and outside any searchable project available to it. The public examples here are unsuitable as confidential test items. Counterbalance form assignment and check for item exposure.
- Specify acceptable alternatives and scoring anchors before testing. Blind scorers to group, double-score a subset and report agreement plus a plan for discrepancies. Preserve responses made before any optional rescue help. Record rule violations and predefine how compromised items enter the analysis.
- Estimate the assigned-group difference in delayed transfer, in percentage points with a confidence interval. Prespecify baseline adjustment, sample-size rationale, dependence across learners, classes and items, and the population of inference. Show group means as well as the contrast.
- Keep practice accuracy, immediate independence, delayed retention, effort and confidence calibration secondary. For a full-credit forecast expressed as a probability, average the squared difference from the binary outcome across items. This [Brier score](https://doi.org/10.1073/pnas.2016191118) reflects both calibration and discrimination, as well as the outcome frequency. Also inspect observed frequencies by confidence range when there are enough observations.
- Report all assigned counts, missingness by arm, exclusions, outside practice and sensitivity to plausible missing outcomes. A completers-only comparison may be biased. Treat favorable subsets or unexpected patterns as exploratory.
- If practice improves but the delayed contrast is uncertain, report both. If a precise interval excludes the prespecified worthwhile gain, reconsider the added complexity. A worse delayed outcome or selective dropout warrants investigation even when students prefer the tutor.

Protect participant privacy, separate consent from grading, obtain applicable institutional review and avoid posting learner transcripts. The [evidence notes](../skills/general-learning/references/learning-science-principles.md) describe the research that motivated the design.
