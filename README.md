# TakeMeter — Re:Zero Comment Classifier

A multi-class text classifier trained on YouTube comments from a Re:Zero anime short. The classifier sorts comments into four categories — **knowledgeable**, **meme**, **off-topic**, and **larp** — to identify which fans accurately understand the show versus those making jokes, going off-topic, or spreading inaccurate lore.

---

## Evaluation Report

The goal of this classifier was to sort Re:Zero YouTube comments into four categories — knowledgeable, meme, off-topic, and larp — to distinguish fans who actually understand the show from those making jokes, going off-topic, or spreading inaccurate information.

The fine-tuned DistilBERT model only succeeded at one of those four labels. It predicted `knowledgeable` for every comment in the 30-example test set, achieving 56.7% accuracy by defaulting to the majority class rather than learning to distinguish between them. Two factors explain this: first, the training set was class-imbalanced — 55% of the 200 labeled comments were `knowledgeable`, so the model learned that predicting that label was a safe bet. Second, classifying memes, larps, and off-topic comments requires understanding Re:Zero lore and internet humor conventions, neither of which DistilBERT has. The zero-shot Groq baseline (86.7%) significantly outperformed the fine-tuned model because a large language model already has that world knowledge built in.

## Community

The Community I choose was the Re:zero community because I know that the show has some great lore that can get complicated at times and ive been seeing alot of memes/jokes online recently about the show. So classifying if certain comments made about the show are accurate to the show or if people are spreading the wrong information or just mentioning a current meme about the show

## Data Collection Plan

The plan for collecting the data from the Re:zero community was collecting the comments from a youtube short about Re:zero, specifically about a fun fact from the show that would only make sense if you watched atleast a season of the show. To help collect the comments, I used a pulbic github repo called yt-dlp

## LABELS

Larp : Comment written by an individual who does not watch or accuratley portray information about the show in a serious manner, jokes do not count.

Example :"No. Reinhard genuinely thinks of Subaru as a friend. He's the only one who has ever said that to him. Reinhard putting his hand on the hilt is just him resting his hand there. Not preparing to draw it"

Example : "No way Theresia is stronger than Regulus💀"

Edge Case : "It's not about your strength it's about your spirit" (seems like a statement from the show but its not confirmed)


Knowledgable : Comment written by a individual who understands and correctly explains the show Wether its jokey or serious, theories also count if they are backed by confirmed evidence

Example : "Also drawn it against cecilus and emilia and puck"

Example :"Canonically he drew it before on 3 different people Subaru just another person he could draw it against  We don't know who 2 of the people are but we know he drew it against the strongest in vollachia cecilius the blue lighting"

Edge Case: "Bro knows that he can climb the stairs that even Reinhard can't get near" (Correct statement but very vague and might be understood as a joke)

Meme : Comment written by a individual who is making a joke or sarcastic remark about the show, even with some accurate information to make the joke land better

Example : "REINHARD UNSHETHE ME THIS INSTANT!! THIS IS EMILIAS KNIGHT WERE UP AGAINST!!"

Example : "The sword: bro we are fucked this is episode 1 Natsuki Subaru, draw me in this instant we need to fight or run right now!"

Edge Case: "I know this guy is strong, i just don’t have any proof" (True Statement written as a joke)


Off-topic : Comment that makes no claim about the show at all — episode questions, watch recommendations, unrelated references, or reaction-only comments

Example : "Which episode was this?"

Example : "I’m still don’t know, should I watch this anime to look at all the pain in Subaru’s eyes, or just keep enjoying shorts..."

Edge Case: "This sword knew subaru had as much aura as Escanor" (references Re:Zero characters but makes no lore claim — just a comparison to a different anime, easy to mistake for a Meme)


## Baseline Description

The zero-shot baseline used the **Groq API** (`llama3-8b-8192`) with no training or fine-tuning. Each comment from the test set was sent to the model one at a time with a fixed system prompt that defined all four labels and provided one example per label. The model was instructed to respond with only the label name and no explanation.

**System prompt:**

```
You are classifying comments from Re:Zero shorts on youtube.
Assign each post to exactly one of the following categories.

Larp : Comment written by an individual who does not watch or accurately portray
information about the show in a serious manner, jokes do not count.
Example: "No. Reinhard genuinely thinks of Subaru as a friend..."

Knowledgeable : Comment written by an individual who understands and correctly
explains the show. Whether its jokey or serious, theories also count if they
are backed by confirmed evidence.
Example: "Also drawn it against cecilus and emilia and puck"

Meme : Comment written by an individual who is making a joke or sarcastic remark
about the show, even with some accurate information to make the joke land better.
Example: "REINHARD UNSHETHE ME THIS INSTANT!! THIS IS EMILIAS KNIGHT WERE UP AGAINST!!"

Off-topic : Comment that makes no claim about the show at all — episode questions,
watch recommendations, unrelated references, or reaction-only comments.
Example: "I'm still don't know, should I watch this anime..."

Respond with ONLY the label name. Do not explain your reasoning.

Valid labels: Larp / Knowledgeable / Meme / Off-topic
```

**How results were collected:** The model's raw text response was stripped and lowercased, then matched against the four valid label strings. Any response that did not match a valid label exactly was marked as unparseable and excluded from the accuracy calculation. All 30 test comments returned parseable responses. The predicted label was compared against the human-assigned ground truth label to compute per-class precision, recall, F1, and overall accuracy.

## Overall Accuracy


Outputs from Collab Notebook
==================================================
RESULTS COMPARISON
==================================================
Model                               Accuracy
---------------------------------------------
Zero-shot baseline (Groq)              0.867
Fine-tuned DistilBERT                  0.567
---------------------------------------------

Fine-tuning regression: 0.300



    Accuracy between the baseline and Fine Tuned model shows a decline in accuracy.


🎯 Baseline accuracy: 0.867  (evaluated on 30/30 parseable responses)

Per-class metrics (baseline):
               precision    recall  f1-score   support

knowledgeable       0.89      0.94      0.91        17
         meme       1.00      1.00      1.00         7
    off-topic       1.00      0.50      0.67         4
         larp       0.33      0.50      0.40         2

     accuracy                           0.87        30
    macro avg       0.81      0.74      0.75        30
 weighted avg       0.89      0.87      0.87        30


🎯 Fine-tuned model accuracy: 0.567

Per-class metrics (fine-tuned model):
               precision    recall  f1-score   support

knowledgeable       0.57      1.00      0.72        17
         meme       0.00      0.00      0.00         7
    off-topic       0.00      0.00      0.00         4
         larp       0.00      0.00      0.00         2

     accuracy                           0.57        30
    macro avg       0.14      0.25      0.18        30
 weighted avg       0.32      0.57      0.41        30

## Confusion Matrix

**Fine-tuned DistilBERT — Test Set**

| Actual \ Predicted | knowledgeable | meme | off-topic | larp |
|--------------------|:-------------:|:----:|:---------:|:----:|
| knowledgeable      | 17            | 0    | 0         | 0    |
| meme               | 7             | 0    | 0         | 0    |
| off-topic          | 4             | 0    | 0         | 0    |
| larp               | 2             | 0    | 0         | 0    |

Every comment in the test set was predicted as `knowledgeable`. The model correctly classified all 17 true knowledgeable comments but never once predicted `meme`, `off-topic`, or `larp` — the entire right side of the matrix is zero.



## Wrongly Labeled Examples

--- #1 ---
Text:      @colers2366 i never thought that subaru is a jojo reference... and the fact that he has a time related ability 😭
True:      meme
Predicted: knowledgeable  (confidence: 0.38)
Explanation: The comment contains accurate Re:Zero lore (Subaru's time-related ability, Return by Death) wrapped in a cross-anime joke framing. DistilBERT reads the accurate lore content and classifies it as knowledgeable — it has no knowledge of JoJo or fan humor conventions, so it cannot detect that comparing Subaru to a JoJo character is the joke, not a lore claim.

--- #4 ---
Text:      "Another human? Pathet-OH THS MF DIFFERENT"
True:      meme
Predicted: knowledgeable  (confidence: 0.32)
Explanation: This is a meme format where the speaker dramatically shifts tone mid-sentence with no actual lore content. The model has no understanding of internet humor conventions like the ALL CAPS interruption, so it cannot identify this as a joke and defaults to knowledgeable.

--- #8 ---
Text:      @Aaadapro with ease!?
True:      off-topic
Predicted: knowledgeable  (confidence: 0.31)
Explanation: A 4-word reply to another commenter with zero lore content. With almost no signal to go on, the model defaults to knowledgeable — the majority class making up 55% of training data. This is a direct result of majority-class collapse: the model never learned what off-topic looks like because it was so underrepresented during training.

## Sample Classification
Comments run through the fine-tuned model that were correctly labeled.

Note: All three correct examples below are `knowledgeable` — the model's only predicted class. Because the fine-tuned model collapsed to predicting `knowledgeable` for every input, these are true positives by default rather than by genuine understanding.

--- #5 ---
Text:      @DBZHGWgamer  According to a different reply that's a spoiler from Arc 9.
True:      knowledgeable
Predicted: knowledgeable  (confidence: 0.35)
Explanation: This comment happens to be `knowledgeable` and the model predicted `knowledgeable` — but since the model predicts `knowledgeable` for all 30 inputs, this correct prediction reflects majority-class bias, not recognition of Arc 9 content.

--- #8 ---
Text:      Its becuase he has the witch of envys tainted spirit all over him. thats it. He doesnt have the power to destroy and remake the worlds but that those worlds are doomed to failure because he dies. The ...
True:      knowledgeable
Predicted: knowledgeable  (confidence: 0.43)
Explanation: A long, lore-dense comment that is genuinely `knowledgeable`. The model's prediction is technically correct, but the higher confidence (0.43) likely comes from the comment's length and structure matching the majority of training examples — not from understanding the Witch of Envy's role in the show.

--- #14 ---
Text:      Subaru's strength isn't even his comabt abilites. I'm pretty sure there's an if story where Subaru and Reinhardt are in a stalemate because Reinhardt keeps killing him but Subaru can't die. The worst ...
True:      knowledgeable
Predicted: knowledgeable  (confidence: 0.41)
Explanation: Another lore-heavy comment the model gets right by defaulting to the majority class. A truly capable model would also correctly classify memes, off-topic replies, and larps — this model never predicts those three classes at all.

## Fine-tuning approach

**Model:** `distilbert-base-uncased`
**Training arguments and what they do:**
| Argument | Value | Purpose |
|---|---|---|
| `num_train_epochs` | 5 *(increased from 3)* | Number of full passes over the training data. Initially set to 3, which left the model underfitting — validation loss was still decreasing at the end of epoch 3. Bumping to 5 gave the model more iterations to learn the minority classes (`meme`, `larp`, `off-topic`) before the learning rate schedule cut it off. |
| `per_device_train_batch_size` | 24 *(increased from 16)* | Number of examples processed per gradient update during training. The default of 16 was increased to 24 because the training set only had 170 examples — a smaller batch meant noisier gradient estimates and more unstable updates. A larger batch produces a more accurate gradient at each step, which matters more when the dataset is tiny. Colab's GPU had enough memory to handle the increase. |
| `per_device_eval_batch_size` | 32 | Larger batch for evaluation only — no gradients are computed so more examples can be held in memory at once, making evaluation faster. |
| `learning_rate` | 2e-5 | How much the model's weights shift per update. 2e-5 is the standard fine-tuning rate for BERT-family models — low enough to preserve pre-trained representations without erasing them. |


## Baseline Description



## Spec Reflection

The spec in planning.md helped me develop and implement my plan by laying out the foundation of 3 labels — Knowledgeable, Larp, and Meme. My plan diverged during the manual pre-labeling phase, when I discovered that a significant number of comments did not fit any of the three original labels. Comments like episode questions, reaction-only replies, and cross-show comparisons made no lore claim about Re:Zero at all, yet they did not fit Larp (which requires a serious incorrect claim) or Meme (which requires a joke about the show). This gap led me to add a 4th label, Off-topic, defined as any comment that makes no claim about the show at all. Adding it reduced overlap between the existing labels and gave the dataset cleaner boundaries for training.



## AI Usage

I directed Claude in three specific ways during this project.

The first was pre-labeling. I fed Claude batches of roughly 20 comments at a time and had it apply my label definitions to each one. I then reviewed every label it assigned, corrected the ones I disagreed with, and tracked whether each label came from the LLM or from me using a `labeled_by` column in the CSV. This let me cover 200 comments much faster than labeling from scratch while keeping human judgment as the final check.

The second was stress-testing the label boundaries. I asked Claude to generate comments that sat between two labels — for example, a comment that was jokey but also accurate, or one that sounded like lore but was not confirmed. This helped me find gaps in my definitions before labeling the full dataset, which is what ultimately led to adding the Off-topic label.

The third was failure analysis. After running both the zero-shot baseline and the fine-tuned model, I gave Claude the list of wrong predictions and asked it to identify patterns. It grouped the errors into three types — memes containing accurate lore, off-topic comments that mention characters, and larps that sound like genuine discussion — which gave me a cleaner way to explain why the fine-tuned model underperformed the baseline.
