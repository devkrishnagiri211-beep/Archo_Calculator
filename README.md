# 📐 Archo_Calculator

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Category](https://img.shields.io/badge/Category-Circular%20%26%20Arc%20Geometry-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> **Archo_Calculator** is a dedicated Python geometric computation engine designed to accurately calculate circular arc properties—specifically **Arc Length**, **Chord Length**, **Central Angle of Arc**, and **Radius**—for engineering, architecture, CAD drafting, and mathematical analysis.

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Core Capabilities](#-core-capabilities)
- [Mathematical Reference & Formulas](#-mathematical-reference--formulas)
- [Geometric Terminology](#-geometric-terminology)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the Application](#running-the-application)
- [Usage Walkthrough & Examples](#-usage-walkthrough--examples)
- [Edge Cases & Precision Notes](#-edge-cases--precision-notes)
- [Roadmap & Future Enhancements](#-roadmap--future-enhancements)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🔍 Overview

Working with curved structures—such as arches, vaults, circular ramps, pipe bends, road curves, and mechanical gear profiles—requires fast and reliable conversions between linear and angular circular parameters. 

**Archo_Calculator** (`papa.py`) eliminates manual trigonometric lookups by providing a streamlined command-line calculator that solves for the four foundational parameters of any circular arc:
1. **Arc Length ($L$)**
2. **Chord Length ($c$)**
3. **Angle of Arc / Central Angle ($\theta$)**
4. **Circle Radius ($r$)**

---

## 🚀 Core Capabilities

- **🔵 Arc Length Solver:** Computes the exact curved distance along the circumference of a circle given the radius and central angle.
- **📏 Chord Length Solver:** Determines the straight-line distance connecting the two endpoints of an arc.
- **📐 Central Angle Solver:** Calculates the subtended angle at the center of the circle from known linear dimensions (supports both degree and radian workflows).
- **⭕ Radius Solver:** Reconstructs the full circle's radius from partial arc or chord measurements—essential when surveying or reverse-engineering existing physical curves.
- **⚡ Lightweight & Zero-Dependency:** Runs cleanly using Python's built-in `math` library without requiring heavy external packages.

---

## 🧮 Mathematical Reference & Formulas

The underlying calculations in `papa.py` are governed by standard Euclidean circular geometry:

### 1. Using Central Angle in Radians ($\theta_{\text{rad}}$)

| Target Parameter | Symbol | Formula | Required Inputs |
| :--- | :---: | :--- | :--- |
| **Arc Length** | $L$ | $L = r \cdot \theta_{\text{rad}}$ | Radius ($r$), Angle ($\theta$) |
| **Chord Length** | $c$ | $c = 2r \cdot \sin\left(\frac{\theta_{\text{rad}}}{2}\right)$ | Radius ($r$), Angle ($\theta$) |
| **Central Angle** | $\theta_{\text{rad}}$ | $\theta_{\text{rad}} = \frac{L}{r}$ | Arc Length ($L$), Radius ($r$) |
| **Radius (from Arc)** | $r$ | $r = \frac{L}{\theta_{\text{rad}}}$ | Arc Length ($L$), Angle ($\theta$) |
| **Radius (from Chord)** | $r$ | $r = \frac{c}{2 \cdot \sin\left(\frac{\theta_{\text{rad}}}{2}\right)}$ | Chord Length ($c$), Angle ($\theta$) |

### 2. Using Central Angle in Degrees ($\theta^\circ$)

Since standard user inputs are often measured in degrees, conversions use:

$$\theta_{\text{rad}} = \theta^\circ \times \frac{\pi}{180^\circ}$$

| Target Parameter | Formula (Degrees) |
| :--- | :--- |
| **Arc Length ($L$)** | $L = 2\pi r \left(\frac{\theta^\circ}{360^\circ}\right)$ |
| **Chord Length ($c$)** | $c = 2r \cdot \sin\left(\frac{\theta^\circ}{2}\right)$ |
| **Central Angle ($\theta^\circ$)** | $\theta^\circ = \frac{L \cdot 360^\circ}{2\pi r}$ |
| **Central Angle from Chord ($\theta^\circ$)** | $\theta^\circ = 2 \cdot \arcsin\left(\frac{c}{2r}\right) \times \frac{180^\circ}{\pi}$ |

---

## 📐 Geometric Terminology

- **Radius ($r$):** The constant distance from the center point of the circle to any point along the arc.
- **Arc Length ($L$):** The distance along the curved path between the start and end points of the arc.
- **Chord Length ($c$):** The shortest straight-line segment joining the two endpoints of the arc ($c \le L$ for all valid arcs, with $c = 2r$ when $\theta = 180^\circ$).
- **Central Angle ($\theta$):** The angle formed at the circle's center by the two radii extending to the endpoints of the arc.

---

## 📁 Project Structure

```text
Archo_Calculator/
├── papa.py          # Core Python script containing arc, chord, angle, and radius solvers
├── .gitignore       # Specifies untracked files and Python cache directories to ignore
└── README.md        # Comprehensive project documentation
