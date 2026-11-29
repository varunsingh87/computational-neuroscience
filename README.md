# Computational Neuroscience Self-Study

This is a repository of my personal projects in my self-study of the techniques used in computational neuroscience, particularly ML and DL topics applied to visual system modeling. 

## Projects

Each module in the syllabus PDF is represented by a Python notebook file. It started with a mathematical derivation and 1 or 2 research papers. Then I implement a model in Numpy, the equivalent in PyTorch, and perform some analysis when applied to the brain. 

1. Module 1: Linear Readouts
2. Module 2: Convolutions, Receptive Fields, and Regularizations
3. Population Geometry and Dimensionality Reduction
4. LN and GLM (Neural Encoding) Models
5. Representational Similarity Analysis

I paired these projects with readings of relevant sections of _Elements of Statistical Learning_ and _Deep Learning Book_.

## Usage

On my MacOS, homebrew prevents me from just running `pip install` globally because it's bad practice. I would have to append `--break-system-packages` to override this default. 
I instead use a Python virtual environment to install the packages called `mldlenv` using these commands:
```bash
python3 -m venv mldlenv
source mldlenv/bin/activate
pip install [reportlab]
```

