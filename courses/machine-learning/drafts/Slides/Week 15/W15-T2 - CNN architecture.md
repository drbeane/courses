---
marp: true
title: "Week 15: CNN architecture"
paginate: true
---

# CNN architecture
### Week 15 · Lesson 2
DSCI 408/508 Machine Learning

---

## Convolutional layers

- Many filters → a stack of feature maps, then ReLU.
- **Stride**: how far the filter moves. **Padding**: zeros around the edge.
- Stacked layers: edges → textures → parts.

---

## Max pooling

$$\begin{bmatrix} 1 & 3 & 2 & 0 \\ 5 & 6 & 1 & 2 \\ 0 & 2 & 4 & 8 \\ 1 & 1 & 3 & 7 \end{bmatrix} \longrightarrow \begin{bmatrix} 6 & 2 \\ 2 & 8 \end{bmatrix}$$

Less computation, less overfitting, less sensitivity to small shifts.

---

## The full network

Image → Conv + ReLU → Conv + ReLU → Max pool → Flatten → Dense + ReLU → Output

- **Feature extractor**: convolution and pooling.
- **Classifier**: dense layers.
- **Transfer learning**: start from a network trained on millions of images.
