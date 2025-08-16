# analysis.py - Marimo Notebook
# Contact: 24f2005847@ds.study.iitm.ac.in
# This notebook demonstrates variable dependencies, interactivity, and dynamic markdown.

import marimo

app = marimo.App()

# --- Cell 1: Define initial dataset and imports ---
@app.cell
def __():
    import numpy as np
    import matplotlib.pyplot as plt
    # dataset: y = a * x^2 + noise
    x = np.linspace(-10, 10, 200)
    return np, plt, x
# Data flow: Provides x to next cells.

# --- Cell 2: Slider for controlling parameter 'a' ---
@app.cell
def __(mo):
    a_slider = mo.ui.slider(-5, 5, 1, value=1, label="Coefficient a")
    a_slider
    return a_slider,
# Data flow: Provides interactive slider value to computation cell.

# --- Cell 3: Compute dependent variable y based on slider ---
@app.cell
def __(x, a_slider, np):
    a = a_slider.value
    y = a * x**2 + np.random.normal(scale=5, size=len(x))
    return a, y
# Data flow: Depends on x (Cell 1) and a_slider (Cell 2).

# --- Cell 4: Plot the results ---
@app.cell
def __(x, y, plt, a):
    fig, ax = plt.subplots()
    ax.scatter(x, y, alpha=0.6, label=f"y = {a} * x^2 + noise")
    ax.legend()
    ax.set_title("Interactive Quadratic Relationship")
    fig
    return fig,
# Data flow: Depends on y (Cell 3) and x (Cell 1).

# --- Cell 5: Dynamic Markdown output ---
@app.cell
def __(a):
    import marimo as mo
    mo.md(f"### Current model: $y = {a}x^2 + \\epsilon$")
    # Updates live as slider moves
