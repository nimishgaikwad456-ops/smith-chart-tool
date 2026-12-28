<!-- readme-templates:project -->
<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-hero-dark.svg">
  <img alt="smith-chart-tool. A rocket launch drawn like a long-exposure photograph, its trail curving over water. First command: git clone https://github.com/nimishgaikwad456-ops/smith-chart-tool.git" src="./assets/liftoff-hero-light.svg" width="100%">
</picture>
</p>

<p align="center"><b>smith-chart-tool</b></p>

```bash
git clone https://github.com/nimishgaikwad456-ops/smith-chart-tool.git
```

<p align="center"><a href="#project-overview">Project overview</a> · <a href="#installation">Installation</a> · <a href="#features">Features</a> · <a href="#technologies-used">Technologies used</a> · <a href="#project-structure">Project structure</a></p>

## Project overview

A Python and Streamlit tool that designs L-section matching networks to match a load to 50 Ω and shows the path on a Smith chart.

## Installation

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-plan-dark.svg">
  <img alt="The flight plan for installing: Clone (Get the code)." src="./assets/liftoff-plan-light.svg" width="100%">
</picture>
</p>

```bash
git clone https://github.com/nimishgaikwad456-ops/smith-chart-tool.git
cd smith-chart-tool
```

## Features

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-payload-dark.svg">
  <img alt="Features on cards: Calculates inductor and capacitor values for a given load and frequency, Shows the available L-network solutions, Plots the matching path on a Smith chart, Displays the Voltage Standing Wave Ratio (VSWR) before matching." src="./assets/liftoff-payload-light.svg" width="100%">
</picture>
</p>

- Calculates inductor and capacitor values for a given load and frequency
- Shows the available L-network solutions
- Plots the matching path on a Smith chart
- Displays the Voltage Standing Wave Ratio (VSWR) before matching

## Technologies used

- Python, NumPy, Matplotlib, Streamlit

## Project structure

```text
smith-chart-tool/
├── app.py
├── match.py
├── README.md
├── Screenshot (420).png
└── Screenshot (421).png
```

## How to Run

    pip install numpy matplotlib streamlit
    python -m streamlit run app.py

## Author

Nimish Gaikwad, 

Electronics and Telecommunication Engineering

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-orbit-dark.svg">
  <img alt="Now go build something." src="./assets/liftoff-orbit-light.svg" width="100%">
</picture>
</p>
