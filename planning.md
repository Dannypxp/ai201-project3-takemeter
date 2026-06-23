##Description

The community im using in this project is from the fans of the re:zero anime, and the four labels im using to idendtify comments in this community are Larp, Knowledgable and Meme (Off-topic added after pre-label). These labels are important because this show is known for having endless and complicated lore so these labels will help pick out what is correctly is being said about the show compared to people spreading memes.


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

## Community

The Community I choose was the Re:zero community because I know that the show has some great lore that can get complicated at times and ive been seeing alot of memes/jokes online recently about the show. So classifying if certain comments made about the show are accurate to the show or if people are spreading the wrong information or just mentioning a current meme about the show

## Data Collection Plan

The plan for collecting the data from the Re:zero community was collecting the comments from a youtube short about Re:zero, specifically about a fun fact from the show that would only make sense if you watched atleast a season of the show. To help collect the comments, I used a pulbic github repo called yt-dlp

## Evaluation Metrics

The metrics I will use to evaluate my model will be precision, recall and a confusion matrix to see the different ways how the classifier would either misclasffiy a comment or be confident in its choice.

## Definition of Success

A good enough perfomance for this classifier to be genuinly useful to me is a accuracy of 95% above because in a communitty that gets over a 1000 comments an hour, that would be alot of misclassified comments. Even a classifier with a 99% accuracy rate would get 10 out of 1000 comments wrong which would add up to 240 comments a day.

## AI Tool Plan

The AI Tool I plan on using during this project will be claude. I will first use claude to stress test my labels on a small dataset to decide wether my labels need tighting before I classify the other 250 comments. I will also use claude to pre-label a batch of examples to see if my labels will provide a decent even spread and not an abundance of a certain label on the whole data set. I will provide an extra row in the csv to label wether the LLM or myself labeled the comment. The failure analysis will also be assisted by claude to see if any patterns pop up in the mislabeled comments and figure out how to improve accuracy. Depending on the amount of misclassified labels, around 10% might convery that a 4th label will be neccesary to have even more rules to properly classify certain comments (ex. Theories label).Ill verify the patterns by creating a temporary label to see if the same comments given by the llm end up in the label thats supposedly close to their rules.


# AI Feedback

The biggest gaps I see in your label definitions:

Correct info + jokey tone — your Knowledgeable and Meme labels don't account for this well. Right now a comment has to be either serious-accurate or jokey, but many fan comments are both.
Wrong info + jokey tone — Larp is defined around sincerity ("does not watch...in a serious manner"), but Meme is also not serious. You may want a rule like: if it's wrong AND jokey, label it Larp so the two don't bleed together.
Speculative lore — your edge case for Larp hints at this, but a lot of Re:Zero discourse is fans theorizing. You might want to decide upfront whether a well-reasoned but unconfirmed theory counts as Knowledgeable or Larp.

# After Second Revision

Label	    Tone	     Accuracy

Larp	    Serious	    Wrong

Knowledgeable	Either	Correct 
                        (primary purpose = inform)

Meme	    Jokey(primary purpose = humor)	        Either