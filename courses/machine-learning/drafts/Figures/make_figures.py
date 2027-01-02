"""Figures for the DSCI 408/508 machine learning lessons. Usage: python figures.py <out_dir>"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from sklearn.datasets import make_moons, make_blobs, make_circles, make_classification, load_digits
from sklearn.linear_model import LinearRegression, LogisticRegression, Ridge, Lasso
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.cluster import KMeans
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import cross_val_predict
from sklearn.metrics import roc_curve, roc_auc_score
from sklearn.tree import DecisionTreeRegressor

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
C0, C1 = 'salmon', 'cornflowerblue'
plt.rcParams.update({'font.size': 11, 'axes.grid': True, 'grid.alpha': 0.35, 'figure.dpi': 110})


def save(name):
    plt.tight_layout()
    plt.savefig(os.path.join(out, name), dpi=130, facecolor='white')
    plt.close('all')
    print('wrote', name)


def regions(ax, model, X, y, colors=(C0, C1), n=300, pad=0.5):
    x0, x1 = X[:, 0].min() - pad, X[:, 0].max() + pad
    y0, y1 = X[:, 1].min() - pad, X[:, 1].max() + pad
    xx, yy = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, n))
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
    k = len(np.unique(y))
    ax.contourf(xx, yy, Z, levels=np.arange(k + 1) - 0.5, colors=list(colors)[:k], alpha=0.35)
    for i in range(k):
        ax.scatter(X[y == i, 0], X[y == i, 1], c=colors[i], edgecolor='k', s=22, linewidth=0.6)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_xticks([]); ax.set_yticks([])


# Week 1: regression, classification, clustering
rng = np.random.default_rng(1)
x = np.sort(rng.uniform(0, 10, 40)); yv = 2 + 0.8 * x + rng.normal(0, 1.2, 40)
Xm, ym = make_moons(200, noise=0.25, random_state=1)
Xb, _ = make_blobs(300, centers=3, cluster_std=1.1, random_state=4)
fig, ax = plt.subplots(1, 3, figsize=[13, 4])
ax[0].scatter(x, yv, c='orchid', edgecolor='k'); ax[0].plot(x, LinearRegression().fit(x[:, None], yv).predict(x[:, None]), c='k')
ax[0].set_title('Regression: predict a number'); ax[0].set_xlabel('Feature'); ax[0].set_ylabel('Label')
regions(ax[1], LogisticRegression().fit(Xm, ym), Xm, ym); ax[1].set_title('Classification: predict a class')
km = KMeans(3, n_init=10, random_state=1).fit(Xb)
ax[2].scatter(Xb[:, 0], Xb[:, 1], c=km.labels_, cmap=ListedColormap(['#e6a157', '#6aa6d6', '#86c286']), edgecolor='k', s=22)
ax[2].set_title('Clustering: find groups'); ax[2].set_xticks([]); ax[2].set_yticks([])
save('ml-task-types.png')

# Week 2: train/test split and Week 3: k-fold CV
fig, ax = plt.subplots(figsize=[9, 1.4])
ax.barh(0, 80, color=C1, edgecolor='k'); ax.barh(0, 20, left=80, color=C0, edgecolor='k')
ax.text(40, 0, 'Training set (80%)', ha='center', va='center', fontsize=12)
ax.text(90, 0, 'Test set (20%)', ha='center', va='center', fontsize=12)
ax.axis('off'); save('ml-train-test.png')

# Week 3: train/validation/test split
fig, ax = plt.subplots(figsize=[9, 1.4])
ax.barh(0, 60, color=C1, edgecolor='k'); ax.barh(0, 20, left=60, color='#f2cf7a', edgecolor='k'); ax.barh(0, 20, left=80, color=C0, edgecolor='k')
ax.text(30, 0, 'Training set (60%)', ha='center', va='center', fontsize=12)
ax.text(70, 0, 'Validation set (20%)', ha='center', va='center', fontsize=11)
ax.text(90, 0, 'Test set (20%)', ha='center', va='center', fontsize=12)
ax.axis('off'); save('ml-train-val-test.png')

fig, ax = plt.subplots(figsize=[9, 3.4])
for i in range(5):
    for j in range(5):
        ax.barh(i, 20, left=20 * j, color=C0 if i == j else C1, edgecolor='k')
    ax.text(-2, i, f'Model {i + 1}', ha='right', va='center')
ax.invert_yaxis(); ax.set_xlim(-18, 100); ax.axis('off')
ax.set_title('5-fold cross-validation: each fold is the validation set once (red)')
save('ml-kfold.png')

# Week 3 and 13: polynomial fits
rng = np.random.default_rng(1)
xp = rng.uniform(-4, 4, 50); yp = 0.3 + 0.05 * xp + 0.001 * xp ** 7 + rng.normal(0, 2, 50)
xc = np.linspace(-4.2, 4.2, 300)
fig, ax = plt.subplots(1, 3, figsize=[13, 3.8])
for a, d, t in zip(ax, [1, 5, 15], ['Too simple (degree 1)', 'About right (degree 5)', 'Too flexible (degree 15)']):
    pf = PolynomialFeatures(d); sc = StandardScaler()
    m = LinearRegression().fit(sc.fit_transform(pf.fit_transform(xp[:, None])), yp)
    a.scatter(xp, yp, c='orchid', edgecolor='k', s=25)
    a.plot(xc, m.predict(sc.transform(pf.transform(xc[:, None]))), c='k')
    a.set_ylim(-20, 20); a.set_title(t)
save('ml-under-over-fit.png')

# Week 4: least squares line with residuals
rng = np.random.default_rng(3)
xs = np.sort(rng.uniform(1, 9, 12)); ys = 3 + 1.1 * xs + rng.normal(0, 1.6, 12)
lr = LinearRegression().fit(xs[:, None], ys); yh = lr.predict(xs[:, None])
plt.figure(figsize=[7, 4.2])
plt.vlines(xs, yh, ys, colors='firebrick', linestyles='dotted', label='Residuals')
plt.scatter(xs, ys, c='orchid', edgecolor='k', zorder=3, s=50)
plt.plot([0, 10], lr.predict([[0], [10]]), c='k', label='Least squares line')
plt.xlabel('x'); plt.ylabel('y'); plt.legend(); save('ml-residuals.png')

# Week 5: sigmoid and logistic boundary
z = np.linspace(-8, 8, 200)
plt.figure(figsize=[7, 3.6])
plt.plot(z, 1 / (1 + np.exp(-z)), lw=2.5, c='steelblue')
plt.axhline(0, ls=':', c='r'); plt.axhline(1, ls=':', c='r'); plt.axhline(0.5, ls='--', c='gray', lw=1)
plt.xlabel('z'); plt.ylabel(r'$\sigma(z)$'); plt.title('The sigmoid function'); save('ml-sigmoid.png')

Xm, ym = make_moons(500, noise=0.15, random_state=1)
fig, ax = plt.subplots(figsize=[6, 4.5])
regions(ax, LogisticRegression().fit(Xm, ym), Xm, ym); ax.set_title('Logistic regression draws a straight boundary')
save('ml-logistic-boundary.png')

# Week 6: ROC curve
X, y = make_classification(1000, n_features=20, n_informative=4, n_clusters_per_class=1, n_classes=10, class_sep=0.8, random_state=2)
y = (y == 1).astype(int)
p = cross_val_predict(LogisticRegression(max_iter=2000), X, y, cv=10, method='predict_proba')[:, 1]
fpr, tpr, th = roc_curve(y, p); auc = roc_auc_score(y, p); i = np.argmax(tpr - fpr)
plt.figure(figsize=[5.6, 5])
plt.plot(fpr, tpr, lw=2.5, label=f'Model (AUC = {auc:.2f})'); plt.plot([0, 1], [0, 1], ls='--', c='gray', label='Random guessing')
plt.scatter(fpr[i], tpr[i], s=80, c='crimson', edgecolor='k', zorder=3, label=f'Best J at t = {th[i]:.2f}')
plt.xlabel('False positive rate'); plt.ylabel('True positive rate'); plt.legend(loc='lower right'); save('ml-roc.png')

# Week 9: tree regions by depth and a small tree
Xm, ym = make_moons(500, noise=0.25, random_state=1)
fig, ax = plt.subplots(1, 3, figsize=[13, 4])
for a, d in zip(ax, [1, 3, 12]):
    regions(a, DecisionTreeClassifier(max_depth=d, random_state=1).fit(Xm, ym), Xm, ym); a.set_title(f'max_depth = {d}')
save('ml-tree-depths.png')
plt.figure(figsize=[11, 5.5])
plot_tree(DecisionTreeClassifier(max_depth=2, random_state=1).fit(Xm, ym), feature_names=['x1', 'x2'], class_names=['red', 'blue'], filled=True, rounded=True, fontsize=10)
save('ml-tree-diagram.png')

# Week 11: tree vs forest, boosting
Xs, ys2 = make_moons(200, noise=0.2, random_state=1)
fig, ax = plt.subplots(1, 2, figsize=[10, 4])
regions(ax[0], DecisionTreeClassifier(random_state=1).fit(Xs, ys2), Xs, ys2); ax[0].set_title('One deep decision tree')
regions(ax[1], RandomForestClassifier(200, random_state=1).fit(Xs, ys2), Xs, ys2); ax[1].set_title('Random forest of 200 trees')
save('ml-tree-vs-forest.png')
rng = np.random.default_rng(2)
xb = np.sort(rng.uniform(0, 10, 80)); yb = np.sin(xb) * 3 + 0.5 * xb + rng.normal(0, 0.6, 80)
fig, ax = plt.subplots(1, 3, figsize=[13, 3.8]); pred = np.full_like(yb, yb.mean())
steps = {0: None}
k = 0
for n in range(1, 51):
    t = DecisionTreeRegressor(max_depth=2).fit(xb[:, None], yb - pred); pred = pred + 0.3 * t.predict(xb[:, None])
    if n in (1, 5, 50):
        ax[k].scatter(xb, yb, c='orchid', edgecolor='k', s=20); ax[k].plot(xb, pred, c='k', lw=2); ax[k].set_title(f'After {n} tree{"s" if n > 1 else ""}'); k += 1
save('ml-boosting-steps.png')

# Week 12: KNN, curse of dimensionality, SVM, kernels
Xk, yk = make_moons(500, noise=0.3, random_state=1)
fig, ax = plt.subplots(1, 3, figsize=[13, 4])
for a, kk in zip(ax, [1, 25, 200]):
    regions(a, KNeighborsClassifier(kk).fit(Xk, yk), Xk, yk); a.set_title(f'K = {kk}')
save('ml-knn-k.png')
rng = np.random.default_rng(1)
fig, ax = plt.subplots(1, 3, figsize=[13, 3.4])
for a, D in zip(ax, [2, 10, 500]):
    d = np.linalg.norm(rng.uniform(0, 1, (5000, D)) - rng.uniform(0, 1, (5000, D)), axis=1) / np.sqrt(D)
    a.hist(d, bins=40, range=(0, 1), color='orchid', edgecolor='k'); a.set_title(f'{D} dimensions'); a.set_yticks([])
    a.set_xlabel('Distance (scaled by √D)')
save('ml-curse-dimensionality.png')
Xv, yv = make_blobs(100, centers=2, cluster_std=2, random_state=1); Xv = Xv + [5, 0]
svc = SVC(kernel='linear', C=1e6).fit(Xv, yv)
fig, ax = plt.subplots(figsize=[6.5, 5])
xx, yy = np.meshgrid(np.linspace(Xv[:, 0].min() - 1, Xv[:, 0].max() + 1, 300), np.linspace(Xv[:, 1].min() - 1, Xv[:, 1].max() + 1, 300))
Z = svc.decision_function(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
ax.contourf(xx, yy, Z, levels=[-1e9, 0, 1e9], colors=[C0, C1], alpha=0.3)
ax.contour(xx, yy, Z, levels=[-1, 0, 1], colors='k', linestyles=['--', '-', '--'])
ax.scatter(Xv[yv == 0, 0], Xv[yv == 0, 1], c=C0, edgecolor='k'); ax.scatter(Xv[yv == 1, 0], Xv[yv == 1, 1], c=C1, edgecolor='k')
ax.scatter(*svc.support_vectors_.T, s=180, facecolors='none', edgecolors='k', linewidth=1.5)
ax.set_title('Maximum margin: support vectors are circled'); ax.set_xticks([]); ax.set_yticks([])
save('ml-svm-margin.png')
Xc, yc = make_circles(200, noise=0.1, factor=0.4, random_state=1); Xn, yn = make_moons(500, noise=0.1, random_state=1)
fig, ax = plt.subplots(1, 3, figsize=[13, 4])
regions(ax[0], SVC(kernel='linear').fit(Xc, yc), Xc, yc); ax[0].set_title('Linear kernel')
regions(ax[1], SVC(kernel='poly', degree=2, C=10).fit(Xc, yc), Xc, yc); ax[1].set_title('Polynomial kernel, degree 2')
regions(ax[2], SVC(kernel='rbf', gamma=1, C=10).fit(Xn, yn), Xn, yn); ax[2].set_title('RBF kernel')
save('ml-svm-kernels.png')

# Week 13: coefficient paths
pf = PolynomialFeatures(11, include_bias=False); Xr = StandardScaler().fit_transform(pf.fit_transform(xp[:, None]))
la = np.linspace(-3, 1, 80); rc, lc = [], []
for a_ in la:
    rc.append(Ridge(alpha=10 ** a_).fit(Xr, yp).coef_); lc.append(Lasso(alpha=10 ** a_, max_iter=200000).fit(Xr, yp).coef_)
fig, ax = plt.subplots(1, 2, figsize=[12, 4])
ax[0].plot(la, np.array(rc)); ax[0].set_title('Ridge (L2) coefficients'); ax[0].set_xlabel(r'$\log_{10}(\alpha)$')
ax[1].plot(la, np.array(lc)); ax[1].set_title('Lasso (L1) coefficients'); ax[1].set_xlabel(r'$\log_{10}(\alpha)$')
ax[0].set_ylim(-15, 15); ax[1].set_ylim(-15, 15)
save('ml-regularization-paths.png')

# Week 14: activations and network regions
z = np.linspace(-5, 5, 200)
fig, ax = plt.subplots(1, 2, figsize=[10, 3.4])
ax[0].plot(z, 1 / (1 + np.exp(-z)), lw=2.5); ax[0].set_title('Sigmoid')
ax[1].plot(z, np.maximum(0, z), lw=2.5, c='darkorange'); ax[1].set_title('ReLU')
save('ml-activations.png')
Xm, ym = make_moons(500, noise=0.25, random_state=1)
fig, ax = plt.subplots(1, 2, figsize=[10, 4])
regions(ax[0], MLPClassifier((1,), max_iter=3000, random_state=1).fit(Xm, ym), Xm, ym); ax[0].set_title('One hidden neuron')
regions(ax[1], MLPClassifier((8, 8), max_iter=3000, random_state=1).fit(Xm, ym), Xm, ym); ax[1].set_title('Two hidden layers of 8 neurons')
save('ml-nn-regions.png')

# Week 15: a filter applied to a digit
dg = load_digits(); img = np.kron(dg.images[0] / 16, np.ones((3, 3)))
f1 = np.array([[-1, 1, 0]] * 3); f2 = f1.T
def conv(im, f):
    h, w = im.shape[0] - 2, im.shape[1] - 2
    return np.array([[np.sum(im[i:i + 3, j:j + 3] * f) for j in range(w)] for i in range(h)])
fig, ax = plt.subplots(1, 3, figsize=[11, 3.8])
ax[0].imshow(img, cmap='binary'); ax[0].set_title('Input image')
ax[1].imshow(conv(img, f1), cmap='RdBu', vmin=-2, vmax=2); ax[1].set_title('Vertical-edge filter')
ax[2].imshow(conv(img, f2), cmap='RdBu', vmin=-2, vmax=2); ax[2].set_title('Horizontal-edge filter')
for a in ax: a.axis('off')
save('ml-conv-filters.png')

# Week 1: three algorithms on the same data
Xm, ym = make_moons(500, noise=0.25, random_state=1)
fig, ax = plt.subplots(1, 3, figsize=[13, 4])
regions(ax[0], LogisticRegression().fit(Xm, ym), Xm, ym); ax[0].set_title('Logistic regression')
regions(ax[1], DecisionTreeClassifier(max_depth=5, random_state=1).fit(Xm, ym), Xm, ym); ax[1].set_title('Decision tree')
regions(ax[2], KNeighborsClassifier(25).fit(Xm, ym), Xm, ym); ax[2].set_title('K-nearest neighbors')
save('ml-three-models.png')

# Week 10: grid vs random search
rng = np.random.default_rng(3)
g = np.linspace(0.1, 0.9, 3); gx, gy = np.meshgrid(g, g)
rx, ry = rng.uniform(0.05, 0.95, 9), rng.uniform(0.05, 0.95, 9)
fig, ax = plt.subplots(1, 2, figsize=[10, 4.6], sharey=True)
xs = np.linspace(0, 1, 200); curve = np.exp(-((xs - 0.62) ** 2) / 0.01)
for a, px, py, t in [(ax[0], gx.ravel(), gy.ravel(), 'Grid search: 3 distinct values'), (ax[1], rx, ry, 'Randomized search: 9 distinct values')]:
    a.plot(xs, 1.05 + 0.25 * curve, c='k'); a.scatter(px, py, s=60, c='cornflowerblue', edgecolor='k', zorder=3)
    a.vlines(px, 0, 1.05, colors='gray', linestyles=':', lw=1)
    a.set_xlim(0, 1); a.set_ylim(0, 1.35); a.set_title(t); a.set_xlabel('Important hyperparameter')
ax[0].set_ylabel('Unimportant hyperparameter')
save('ml-grid-vs-random.png')
