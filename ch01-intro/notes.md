## WHAT IS A LLM?

It is a computational system that can predict the next word from previous words. We use the term LLM to refer to language models built from various neural network architecture that takes as input context, the sequence of words seen so far, and return a probability for each next word. Language Model are Large in the sense that they consist of a neural network with many layers.

## WHAT DO LLMs LEARN FROM TOKEN PREDICTION?

Text contains enormous amounts of knowledge. Language Models predict upcoming words, trillions of times, this is called pretraining by doing so they induce knowledge. The idea of predicting was formalized in late 1940’s by computer scientist Claude Shannon. Prompting is just word prediction. Prompting works by the same idea of predicting upcoming tokens. How? Give an LLM a prompt; Have it generate the most likely next word; Add that word to the context and Repeat

## UNDERPINNINGS: NEURAL NETWORKS AND EMBEDDINGS

Modern implementations of language models draw on neural networks and embeddings. Neural networks as basic machine-learned computational elements. They are the fundamental computational tool for language processing. Embeddings are vectors, a list of numbers used in the network to represent the meaning of tokens, phrases, and sentences in context.

## A BRIEF HISTORY OF SPEECH AND LANGUAGE PROCESSING

The first movement was in 1960’s toward modeling language based on symbolic structure. The second was called revival of empiricism when the field moved back toward statistical and neural model beginning various times between 1975 and 1988 and lasting until 2017. The third was the development of prompting in 2019.

## LINGUISTIC STRUCTURE AND INTERPRETABILITY

In early NLP, linguistic structure was a central step in process of building meaning representation. In modern NLP we have other ways of building meaning representations: Word prediction and embeddings; and instead, linguistic structure plays: (1) Interpretability of LLMS and (2) Applications to social and cognitive science. The goal of interpretability is understand interns of how a neural network processes language.

## HOW LANGUAGE MODELS ARE TRAINED

Modern language models have four stages of training:

1. **Pre-training:** Train LLMs to predict the next word. Open LLMs are mainly trained on the web. The model is training to predict the next word modify weights to minimize prediction error
2. **Instruction tuning:** LMs are text predictors, but don’t know we want an assistant. So continue training the model on a big dataset of instructions to predict only the responses for each instruction, word by word.
3. **Preference Alignment:** The model is training to try to match human preferences with the goal of making it less harmful and more helpful. The models are trained to produce the chosen and not the rejected one.
4. **Reinforcement Learning:** How to train models on lots of examples of good reasoning chains? We use reinforcement learning to reward the model when it gets right answers.

## INFERENCE

Means running the model and generate text. LLMs usually have a system prompt, a single text that is the first instruction to the language model. So models are just doing conditional generation because prompt is just a word prediction.

## AGENTS

Is an LLMs that has the power to autonomously act in the world, by calling other programs. For example an LLM can call a search engine to get up-to-date information.

## EVALUATING LARGE LANGUAGE MODELS

The most common thing to measure is the accuracy. We can measure accuracy in this way by creating a test set. A test set is a set of data used to evaluate a system.

Another way to evaluate language models is to measure how well they predict unseen text. A better language model should be more accurate at predicting upcoming tokens.

Accuracy is really great for math or factoid questions, or even for word prediction in a text, But there are many useful problems where there are many possible correct answers. In these subjective cases the best thing we can do is ask people what they think. However it’s expensive, inconvenient, and tiresome for the people involved to constantly be measuring the output of our algorithms or systems. So it’s more common now to use LLMs instead of humans to evaluate LLMs.

Another way is proxy metric: a formal metric that is easy to compute automatically. Not as good as having humans but far more convenient.

## SAFETY AND ALIGNMENT

Creating artificial agents without considering the ethical and human concerns can lead to tragedy. Alignment is the goal of getting LMs to avoid harms by acting in ways that align with human needs and values.

## ANTHROPOMORPHISM AND TERMINOLOGY

We often refer to language models using words whose meaning historically refer to human concepts like learn, forget, predict, answer, assume, knowledge, train, prompt, guess, think, deceive. This is anthropomorphism a natural and long-standing practice for talking about machines or animals or natural forces.
