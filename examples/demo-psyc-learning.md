# Would a cat with elephant skin still look like a cat?

[Psychology prompt](../psyc-learning.md) · [Paper rubric](../skills/psyc-learning/references/paper-critique-rubric.md) · [Design checklist](../skills/psyc-learning/references/experimental-design-checklist.md)

A scripted seminar exchange about a real study. The student, the dialogue, the arithmetic exercise and the follow-up task are invented. The reported experimental results come from [Geirhos et al. (ICLR 2019), *ImageNet-trained CNNs are biased towards texture. Increasing shape bias improves accuracy and robustness*](https://openreview.net/references/pdf?id=SynkIz9lV), especially sections 3.1–3.2, Figures 4–5 and footnote 3. No figures are reproduced.

## Begin with the student's claim

**Student** — I'm presenting Figure 4. My slide says “Humans recognize shapes. AI just recognizes textures.” I already read the results, so I know which side won.

**Tutor** — Try a case where the cues agree. Imagine both a person and a classifier correctly label an ordinary striped tiger. What does their agreement tell you about which cue each used?

**Student** — Almost nothing. It could be the outline or the stripes.

**Tutor** — Good. On the study's conflict images, the object's shape suggests one category and its surface texture suggests another. What observable response would count as a vote for shape on a cat-shaped image with elephant skin?

**Student** — Choosing cat. I thought 95.9% meant people got 95.9% of the images correct.

**Tutor** — Check the denominator. Figure 4 and footnote 3 separate choices matching either cue from other choices. Try invented data. Out of 100 responses, 60 match shape, 20 match texture and 20 match neither. What share favors shape among the responses that match one of the cues?

**Student** — 60/80, so 75%. But across everything it would be 60%.

**Tutor** — Exactly. Section 3.1 reports 95.9% shape choices for humans and 22.1% for the ImageNet-trained ResNet-50 **among choices matching one of the cues**. Those percentages describe a response preference. Errors outside that pair matter for overall performance. How would you rewrite the slide?

**Student** — On these conflict images, humans usually chose the shape label and this particular network usually chose the texture label, among the choices matching either cue. I want to say the network's architecture forces it to do that.

## Find a competing explanation

**Tutor** — Consider two accounts. One says that architecture fixes a preference for texture. The other says the preference depends on which cues were reliable during training. What result would put the first account in trouble?

**Student** — Hold the architecture fixed and train it on images where texture no longer predicts the label. If it starts picking shape, architecture alone can't force the old preference.

**Tutor** — That's the relevant comparison in Figure 5 and section 3.2. With the same ResNet-50 architecture, the authors report roughly 22% shape choices after ImageNet training and 81% after Stylized-ImageNet training. Since you've seen the paper, we'll count that as a reconstruction. What stronger claim would still be risky?

**Student** — That 81% means it's now seeing the world the same way humans do.

**Tutor** — Right. The label might follow one feature such as ear shape. How could we distinguish reliance on one local feature from sensitivity to the whole arrangement?

**Student** — Move the ears and eyes around but leave all the parts in the picture. If the network still says cat, it's using parts.

**Tutor** — That's a useful start. A single correct choice is weak evidence. Moving parts can also introduce editing artifacts. What comparison would keep the editing similar while changing the arrangement?

**Student** — Cut and paste in both conditions. In one, paste the parts back in place. In the other, rearrange them. Keep the local patches and texture the same. Check the parts are still recognizable. Compare the drop in cat responses across conditions on unseen images.

**Tutor** — That tests a specific contrast. A model relying only on the presence of the patches predicts little loss if patch visibility is preserved. A model relying on their arrangement predicts a larger loss. Compare the size of that drop between people and models directly, with uncertainty across people and images. Even matching drops would leave other mechanisms possible. This is our proposed follow-up.

## Give the learner a new inference to make

**Student** — Let me try one outside vision. No hints.

**Tutor** — Copy this hypothetical task, close the chat and write a short verdict before reopening it.

> Two readers score 90% on familiar sentences. In these sentences, word order and everyday expectations always point to the same person performing the action. A researcher concludes that the readers use the same strategy. Evaluate the conclusion and propose one test with different predictions.

**Student** — On paper before reopening. Same score, but one reader could use expectations and the other could use word order. Try “The mouse chased the cat” and ask who chased whom. Someone using normal expectations might choose the cat, someone using the order should choose the mouse. I'd need lots of pairs and controls for what people actually expect.

**Tutor** — Your test breaks the agreement between the two cues and predicts opposite choices. Vary the nouns and balance which animal comes first so one repeated noun can't explain success. You transferred the idea to language today. We have no delayed result yet.

**Answer-free return note**

> In one week, give me an unfamiliar study to evaluate with pencil and paper. Ask for a defensible conclusion and a follow-up test. Wait for my reasoning.

## What changed in the presentation?

| Initial slide | Defensible revision |
| --- | --- |
| “Humans recognize shapes. AI just recognizes textures.” | “When shape and texture conflicted, humans and one ImageNet-trained network favored different cues among responses that matched either cue.” |
| “The architecture forces texture use.” | “The same architecture showed different preferences under different training conditions. This challenges a fixed preference and leaves the mechanism open.” |

A good critique can be specific without dismissing the study. Here the denominator, the scope of “AI” and the difference between a behavioral pattern and a mechanism each change what the slide can claim.
