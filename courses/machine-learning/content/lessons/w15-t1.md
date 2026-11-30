# Week 15: Images and convolutional filters

**DSCI 408/508 Machine Learning** · Neural networks

Convolutional neural networks are designed for images. This lesson explains how images are stored as arrays of numbers, why ordinary dense networks are a poor fit for them, and how convolutional filters detect local patterns such as edges.

## Images as arrays

To a computer, a grayscale image is a two-dimensional grid of numbers, one per **pixel**, each giving the brightness at that point. The MNIST dataset of handwritten digits, a classic benchmark, contains 70,000 images of 28 by 28 pixels, each labeled with the digit 0 through 9. Each image is a $28 \times 28$ array, and pixel values are usually scaled from the range 0 to 255 down to the range 0 to 1.

A color image has three such grids, called **channels**, holding the red, green, and blue intensities. A color image of 224 by 224 pixels is therefore a $3 \times 224 \times 224$ array, with over 150,000 values.

## The trouble with dense networks

We could flatten an image into a long list of pixel values and feed it to the dense networks from Week 14. That works reasonably well for MNIST, but it has two serious problems.

- **It ignores spatial structure.** Flattening throws away the information that two pixels are neighbors. A dense network has to rediscover, from data alone, that nearby pixels belong together.
- **It needs a huge number of weights.** A dense layer of 1,000 neurons on a $3 \times 224 \times 224$ image needs about 150 million weights in its first layer alone. A network that large is slow to train and overfits easily.

There is also a deeper issue. A pattern such as an edge or an eye means the same thing wherever it appears in an image. A dense network must learn to recognize it separately at every position. Convolutional networks build in the idea that the same pattern detector should be used everywhere.

## Convolutional filters

A **filter**, also called a **kernel**, is a small grid of weights, commonly $3 \times 3$ or $5 \times 5$. To apply a filter to an image, we place it over a patch of the same size, multiply each filter weight by the pixel beneath it, and add up the results. This single number, the filter's **activation** at that position, measures how closely the patch matches the pattern encoded by the filter.

For example, consider the filter

$$\begin{bmatrix} -1 & 1 & 0 \\ -1 & 1 & 0 \\ -1 & 1 & 0 \end{bmatrix}$$

It gives a large positive activation where a dark column of pixels sits just to the left of a bright one, which is a vertical edge. Over a uniform patch, the negative and positive weights cancel, and the activation is near zero.

**Convolution** is the process of sliding the filter across every position in the image and recording the activation at each one. The result is a new grid, called a **feature map**, that shows where in the image the pattern appears. In the figure below, two hand-designed filters are applied to an image of a digit. One responds to vertical edges and the other to horizontal edges, so each highlights different parts of the digit's strokes.

![A handwritten digit beside two feature maps. The vertical-edge filter highlights the left and right sides of the strokes, and the horizontal-edge filter highlights their tops and bottoms.](/images/ml-conv-filters.png)

For color images, a filter has one $3 \times 3$ slice per channel, so it is really a $3 \times 3 \times 3$ block of weights. Its activation adds up the products across all three channels, so a single filter can respond to patterns of color as well as shape.

## Learned filters

In a convolutional network, nobody designs the filters by hand. Their weights are parameters, initialized at random and learned by gradient descent, just like the weights of a dense layer. The network discovers whichever filters are most useful for the task. Remarkably, filters learned in the first layer of image networks often resemble edge and color detectors much like the hand-designed ones above.

This design is very efficient. A layer of 32 filters of size $3 \times 3$ on a grayscale image has only $32 \times 9 = 288$ weights, plus 32 biases, no matter how large the image is, because each filter is reused at every position. This reuse is called **weight sharing**.

## Key terms

- **Pixel**: One point in a digital image, stored as a number giving its brightness, or as three numbers for the red, green, and blue channels of a color image.
- **Channel**: One of the grids of values that make up an image, such as the red, green, or blue intensities of a color image.
- **Filter**: A small grid of weights that is slid across an image to detect a local pattern, such as an edge. It is also called a kernel.
- **Convolution**: Sliding a filter across every position of an image and computing its activation at each one.
- **Feature map**: The grid of activations produced by applying one filter across an image, showing where its pattern appears.
- **Weight sharing**: Using the same filter weights at every position of an image, which lets a convolutional layer detect a pattern anywhere with few parameters.
