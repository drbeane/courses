# Week 1: What is machine learning?

**DSCI 408/508 Machine Learning** · Foundations

This lesson introduces machine learning, explains how it differs from traditional programming, and surveys the kinds of problems it is used to solve.

## A working definition

**Machine learning** is a subfield of artificial intelligence that uses computer science, mathematics, and statistics to build algorithms that learn patterns from previously collected data. Once those patterns have been learned, they can be used to make predictions or decisions about new cases without anyone writing explicit rules for them.

For example, a bank might have records of thousands of past loans, each marked as repaid or not repaid. A machine learning algorithm can study those records and produce a model that estimates how likely a new applicant is to repay. Nobody tells the algorithm which combinations of income, debt, and payment history matter. It works that out from the data.

In many cases, this approach is simpler to carry out than writing rules by hand, and it is often more effective, especially when the relationships in the data are complicated.

## Machine learning and traditional programming

In traditional programming, a developer studies a problem and writes the rules that turn inputs into outputs. The computer follows those instructions exactly. This works well when the rules are known, stable, and fairly simple to express, as with calculating sales tax, checking that a form was filled in correctly, or following a fixed business process. Given the same input, a traditional program always produces the same output.

Machine learning reverses this relationship. Instead of writing the rules, a person supplies data, and a learning algorithm finds the patterns. The result is a **model**, which captures relationships that might be too complex, too numerous, or too subtle to write down by hand.

In traditional programming, the rules and the data go in, and answers come out.

```mermaid
flowchart LR
  A[Rules] --> P[Program]
  B[Data] --> P
  P --> C[Answers]
```

In machine learning, the data and the answers go in, and a model that acts as the rules comes out.

```mermaid
flowchart LR
  D[Data] --> L[Learning algorithm]
  E[Answers] --> L
  L --> M[Model]
```

Broadly speaking, traditional programming puts human knowledge directly into rules, while machine learning infers the rules from examples. This makes machine learning especially useful for tasks such as recognizing images, filtering spam, or recommending products, where the "rules" are hard to state and may change over time.

Machine learning also has costs. A model is only as good as the data it learned from, its behavior can be harder to explain than a written rule, and it can make confident mistakes on cases unlike anything it has seen. Much of this course is about measuring and managing those risks.

## Applications of machine learning

Machine learning is used in nearly every field that collects data. The list below gives a sample of applications, grouped by area. It is far from complete.

- **Text and language**: Spam and phishing detection, sentiment analysis, machine translation, and chat assistants.
- **Images and video**: Image classification, object detection, medical image analysis, and reading handwritten text.
- **Audio and speech**: Speech-to-text transcription, voice assistants, and speaker identification.
- **Prediction and forecasting**: House price estimation, demand forecasting, and weather modeling.
- **Recommendation**: Suggesting movies, music, or products based on what similar people chose.
- **Anomaly and fraud detection**: Flagging unusual credit card transactions, network intrusions, or manufacturing defects.
- **Healthcare**: Estimating disease risk, forecasting patient outcomes, and supporting drug discovery.
- **Business operations**: Predicting which customers might cancel a service, setting prices, and targeting marketing.
- **Science and engineering**: Predicting protein structures, optimizing energy use, and detecting equipment faults.
- **Autonomous systems**: Self-driving vehicles, robot navigation, and game-playing agents.

## What this course covers

This course focuses primarily on **supervised learning**, the kind of machine learning in which a model learns from examples that include the correct answers. The weeks are arranged roughly in the order below.

1. The workflow for building and validating a model.
2. Linear models for predicting numbers and classes, and the metrics used to judge them.
3. Preparing real data, which is often messy, for use in a model.
4. Decision trees, tuning, and ensembles of trees.
5. Distance-based models, support vector machines, and regularization.
6. Neural networks, including networks designed for images.

Each week pairs lessons on how a method works with a lesson, marked "In code," that carries the method out in Python.

## Key terms

- **Machine learning**: A subfield of artificial intelligence in which algorithms learn patterns from previously collected data and use them to make predictions or decisions, rather than following rules written by a person.
- **Model**: The result of training a learning algorithm on data. A model takes the details of a new case as input and produces a prediction, such as an estimated price or a class label.
- **Learning algorithm**: A procedure that takes data as input and produces a model, for example by searching for the model that makes the fewest errors on that data.
