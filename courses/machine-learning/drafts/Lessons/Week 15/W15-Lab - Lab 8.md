# Week 15: Lab 8

**DSCI 408/508 Machine Learning** · Neural networks

In this lab, you will build neural networks with PyTorch: a dense network for tabular data and a convolutional network for images of clothing.

## The data

The lab has two parts, each with its own dataset.

- **Forest Cover.** The tabular dataset from Labs 5 and 6, stored as `dsci_408/data/forest_cover.csv`. You will use only its ten numerical features.
- **Fashion-MNIST.** A dataset of 28 by 28 grayscale images of clothing items, in ten classes such as shirts, sneakers, and bags. It has the same format as MNIST but is considerably harder. The notebook downloads it for you.

## What you will do

**Part 1: a dense network for Forest Cover.** These steps are listed in the order you will carry them out.

1. Create feature and label arrays from the ten numerical features, and scale the features. Shift the labels from 1–7 to 0–6, as PyTorch expects.
2. Build a dense network with `nn.Sequential`, and wrap it in `NNet`.
3. Train it, and display its training curves. Adjust the architecture, learning rate, or number of epochs until the validation accuracy reaches the target given in the notebook.
4. Compare its validation accuracy with the best tree-based model from Lab 6.

**Part 2: a CNN for Fashion-MNIST.** These steps are also listed in order.

1. Load the images, scale the pixels, reshape them for a convolutional network, and hold back a test set.
2. Display a grid of sample images with their class names.
3. Train a dense network on the flattened images as a baseline.
4. Build and train a CNN with at least two convolutional layers and one pooling layer. Use a GPU for this step.
5. Report both networks' test accuracy, display the CNN's confusion matrix, and identify the pair of classes it confuses most.

**Part 3: reflection.** In a text cell, explain why the CNN outperforms the dense network on images, and why a CNN would not help with the Forest Cover data.

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.
4. Enable a GPU only when you reach Part 2, Step 4, since Colab limits free GPU time.

> **Instructor note**: Proposed revision of the old Lab 8 (forest cover dense network and Fashion-MNIST). Adds a dense baseline for Fashion-MNIST, a comparison with Lab 6, and a reflection. The "MNIST, not final" variant was not used. The old notebook's first cell still mentions course numbers 435 and 635; update it. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
