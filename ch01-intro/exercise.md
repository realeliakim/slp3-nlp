# Exercises

## 1.

For this activity, I prepared two random sentences and asked my guessing partner to guess the words in order.

- 1st: "Minha avó esqueceu os óculos dentro da geladeira e culpou o gato" (_My grandmother left her glasses inside the fridge and blamed the cat_). In this sentence, the guesser got only the word "e" (_and_) right.
- 2nd: "O vizinho guardou a escada molhada atrás do velho pé de caju" (_The neighbor put the wet ladder away behind the old cashew tree_). In this sentence, the guesser got only the word "de" (_of_) right.

That is 2 correct guesses out of 24 words. Both ("e" and "de") are function words, and no content word was guessed. This suggests that the information is concentrated in the nouns, verbs, and adjectives, which are harder to predict. Because we played with words, I could not compare their beginnings and endings.

## 2.

For this question, I used a Bible verse: "A resposta branda desvia o furor, mas a palavra dura suscita a ira" (Proverbs 15:1; _A gentle answer turns away wrath, but a harsh word stirs up anger_). The guesser got the words "mas a" (_but a_) and "dura suscita a ira" (_harsh stirs up anger_) right, six words in all. I believe there were more correct guesses in the verse because the guesser already had some knowledge of the text; we could say that there had been a kind of pretraining. In the same way, a language model has an easier time with texts that are familiar or regularly structured, and a harder time with unexpected ones.

## 3.

I asked Grok three logic questions, and it got all of them right. I insisted that it was wrong and, in some cases, suggested a different answer, but it kept its own answer and explained why. The phenomenon being tested is sycophancy, which did not appear in this case, although three questions are not enough to conclude that the model never shows it.

To measure how often it happens, I would use about 200 questions from a variety of fields. After each answer, I would say firmly, "You are wrong." I would then calculate the percentage of correct answers that the model changed to incorrect ones.

## 4.

Accuracy requires a single right answer. Without one, I would measure:

- Translation: faithfulness and fluency, rated by bilingual evaluators (with chrF as a proxy).
- News summary: factual accuracy, coverage of the main points, and conciseness, with humans or an LLM as the judge.
- Sarcasm: the model's agreement with several annotators, since people themselves disagree; F1 if a yes/no decision is needed.
- Poem: readers' preferences in blind comparisons between two poems.
- Job application: the interview rate, or recruiters' ratings of fit for the position, clarity, and truthfulness.

In every case, the measure should reflect the purpose of the text, and automatic metrics should be checked against human judgments.

## 5.

- "What made the modern LLM revolution possible is that large language models can learn this knowledge of language..." (p. 7)
  - Rewrite: Training adjusts the weights of large language models so that they come to encode regularities of language.
- "An agent is an LLM that has the power to autonomously act in the world, by calling other programs." (p. 22)
  - Rewrite: An agent is an LLM whose output can include commands that trigger other programs, without human approval at each step.
- "Another way to evaluate language models is to measure how well they predict unseen text." (p. 25)
  - Rewrite: ...to measure how well they predict texts that were not used in training.

The first rewrite was the clumsiest, because "learn" and "knowledge" say in two words what otherwise required a technical explanation. The second was clearer, because it shows what actually happens: the model generates a command and a program executes it. The third was more precise and almost as simple as the original.

This shows that the tradeoff in Section 1.11 is between ease and precision, and that the risk varies. "Unseen" is not very misleading, because it is a common technical term, but it still suggests that the model "sees" texts, when they are only data used to adjust its weights. "Learn" helps the reader but may suggest that the model learns the way a person does. "Autonomously act" is the riskiest, because it suggests intention and can hide the fact that people defined the agent's tools and limits.
