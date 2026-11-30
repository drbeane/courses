# Week 15: CNN architecture

**DSCI 408/508 Machine Learning** · Neural networks

A convolutional neural network stacks convolutional layers, pooling layers, and dense layers into one model. This lesson describes each kind of layer and how they fit together.

## Convolutional layers

A **convolutional layer** applies many filters to its input, each one producing its own feature map. The feature maps are stacked to form the layer's output. A layer with 32 filters applied to a $28 \times 28$ grayscale image produces 32 feature maps, an output of shape $32 \times 28 \times 28$ if the size is preserved. Each feature map passes through an activation function, almost always ReLU.

Two settings control how filters move across the input.

- **Stride** is the number of pixels the filter moves between positions. A stride of 1 visits every position, and a stride of 2 skips every other one, which halves the size of the output.
- **Padding** adds a border of zeros around the input so that the filter can be centered on edge pixels. With the right amount of padding, often called "same" padding, the output has the same height and width as the input.

When convolutional layers are stacked, the filters in a later layer look at the feature maps produced by the earlier one. So later filters detect combinations of earlier patterns. Broadly speaking, early layers respond to low-level features, such as edges and spots of color, middle layers to textures and simple shapes, and later layers to larger parts, such as eyes, wheels, or letters.

## Pooling layers

A **pooling layer** shrinks feature maps by summarizing small blocks of values. The most common kind, **max pooling**, slides a small window, usually $2 \times 2$, over each feature map and keeps only the largest value in each window.

For example, max pooling with a $2 \times 2$ window turns this $4 \times 4$ block into a $2 \times 2$ block:

$$\begin{bmatrix} 1 & 3 & 2 & 0 \\ 5 & 6 & 1 & 2 \\ 0 & 2 & 4 & 8 \\ 1 & 1 & 3 & 7 \end{bmatrix} \longrightarrow \begin{bmatrix} 6 & 2 \\ 2 & 8 \end{bmatrix}$$

A $2 \times 2$ pooling window halves the height and width of each feature map, which cuts the number of values by three quarters. Pooling serves three purposes.

- **It reduces computation** in later layers.
- **It reduces overfitting**, since there are fewer values for the dense layers to fit.
- **It makes the network less sensitive to small shifts.** If a pattern moves by a pixel, the maximum in its window often stays the same.

## Flattening and the classifier

After the convolutional and pooling layers, the output is still a stack of feature maps. A **flatten layer** reshapes it into one long list of values, which is then fed into one or more dense layers, like the networks from Week 14. The final dense layer has one neuron per class.

The two parts of the network have different jobs.

- The convolutional and pooling layers form the **feature extractor**, sometimes called the network's head or backbone. Its output can be thought of as a description of which visual features are present in the image.
- The dense layers form the **classifier**, which uses those features to choose a class.

## A typical architecture

A typical small CNN follows a repeating pattern, listed below from input to output.

1. One to three convolutional layers, each followed by ReLU.
2. A max pooling layer.
3. Steps 1 and 2 repeated a few times, usually with more filters in each successive block, since the feature maps are getting smaller.
4. A flatten layer.
5. One or two dense layers with ReLU.
6. An output layer with one neuron per class.

```mermaid
flowchart LR
  I[Image] --> C1[Conv + ReLU] --> C2[Conv + ReLU] --> P[Max pool] --> F[Flatten] --> D[Dense + ReLU] --> O[Output: one per class]
```

Much larger networks, with dozens or hundreds of layers, use the same building blocks with some additions. Rather than training such networks from scratch, practitioners often start from a network already trained on millions of images and retrain only its last few layers for their own task, a technique called **transfer learning**.

## Key terms

- **Convolutional neural network (CNN)**: A neural network that uses convolutional layers, usually with pooling layers, to learn spatial patterns in images and similar data.
- **Convolutional layer**: A layer that applies a set of learned filters to its input, producing one feature map per filter.
- **Max pooling**: A downsampling operation that keeps only the largest value in each small window of a feature map.
- **Flatten layer**: A layer that reshapes a stack of feature maps into a single list of values, so that it can be fed to dense layers.
- **Stride**: The number of pixels a filter or pooling window moves between positions.
- **Transfer learning**: Reusing a network trained on one task as the starting point for another, usually by retraining only its final layers.
