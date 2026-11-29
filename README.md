# Computational Neuroscience Self-Study

Personal projects where I learn the methods of computational neuroscience from the ground up: machine learning and deep learning models applied to neural data.

## Method

Each module follows the same steps:

1. Derive the math by hand, guided by one or two papers.
2. Build the model in NumPy.
3. Rebuild it in PyTorch.
4. Analyze it against neural data (real or simulated).

I pair each module with chapters from *The Elements of Statistical Learning* (ESL) and the *Deep Learning Book* (DLB).

## Modules

| # | Topic | Result |
|---|-------|--------|
| 1 | Linear readouts | Extract CNN layer activations and fit sklearn.linear_model.Ridge to measure linear decodability |
| 2 | Convolutions, receptive fields, regularization | Build a 3-layer CNN on CIFAR-10 in PyTorch |
| 3 | Population geometry and dimensionality reduction |Run PCA on layer activations; plot eigenspectrum decay to evaluate population manifold dimensionality |
| 4 | LN and GLM encoding models | Fit a Poisson GLM to simulated spike trains; recovered the true filter and bias within noise |
| 5 | Representational similarity analysis | Compute Spearman rank correlation between RDMs to measure brain-model alignment. |

## Usage

Create a virtual environment so the packages stay out of your system Python:

```bash
python3 -m venv mldlenv
source mldlenv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

On macOS with Homebrew, a global `pip install` fails by design. Use the virtual environment instead of overriding it.

Tested on Python [version].