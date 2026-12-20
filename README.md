# Solar System N-Body Simulation

## Overview

This project explores the numerical simulation of gravitational N-body systems, using the Solar System as a starting point.

Development began on July 9, 2026, with the goal of progressively improving the physical models, numerical integration methods, and computational algorithms used in gravitational simulations.

The project is primarily focused on computational physics, numerical analysis, and scientific programming, with particular attention to the accuracy, stability, and computational performance of numerical methods.

The initial implementations are written in Python, with both scalar and vectorized approaches.

## Current Implementations

The repository currently contains the following Python implementations:

- **Scalar implementation:** Direct pairwise gravitational force calculations using nested loops (**the first implementation**).
- **Vectorized implementation:** Array-based calculations designed to reduce Python-level iteration and improve computational efficiency.
- **Numerical integration:** Implementations of classical fourth-order [Runge–Kutta](https://www.differential-equations.com/chapter-8/runge-kutta/) and first-order [Symplectic Euler](https://en.wikipedia.org/wiki/Semi-implicit_Euler_method).

The gravitational interactions are calculated directly between bodies, giving a computational complexity of $$O(N^2)$$ per force evaluation.

These implementations provide a foundation for studying the behaviour of numerical integrators and comparing different approaches to computational physics problems.

## Numerical Methods

Two numerical integration methods are currently implemented:

- **Fourth-order [Runge–Kutta](https://www.differential-equations.com/chapter-8/runge-kutta/) (RK4):** A classical explicit integration method providing fourth-order accuracy for sufficiently smooth problems.
- **[Symplectic Euler](https://en.wikipedia.org/wiki/Semi-implicit_Euler_method):** A first-order symplectic integration method particularly relevant to Hamiltonian systems, where long-term qualitative behaviour and energy evolution are important considerations.

An important objective of the project is to investigate how different integration schemes affect numerical accuracy, stability, and the long-term evolution of gravitational systems.

## Installation and Reproducibility

### Requirements

- Python 3
- NumPy
- Matplotlib

Install the required dependencies using:

```bash
python3 -m pip install numpy matplotlib
```

### Running an implementation

From the repository root, run:

```bash
python3 vectorized/RK4.py
```

The script executes the RK4 implementation. The resulting output depends on the initial conditions and simulation parameters defined in the source file.

## Planned Developments

The project will progressively explore more advanced numerical methods and computational techniques for gravitational N-body simulations.

1. **[IAS15](https://arxiv.org/pdf/1409.4779) integrator (Fortran):** Implement the adaptive, fifteenth-order IAS15 integrator to improve numerical accuracy and investigate long-term gravitational dynamics.
2. **Performance analysis:** Compare the computational cost, accuracy, and long-term numerical behaviour of the different integration methods.
3. **Trajectory visualization:** Improve the visualization of simulated trajectories, including animated representations of the system.
4. **[Barnes–Hut algorithm](https://arborjs.org/docs/barnes-hut):** Implement a hierarchical tree-based approximation for gravitational force calculations to reduce computational complexity and enable simulations involving larger N-body systems.

These developments will be implemented progressively as the project evolves.

## Project Scope

This is an ongoing personal project at the intersection of computational physics, numerical analysis, and scientific computing.

Beyond simulating gravitational systems, the broader objective is to develop a practical understanding of numerical algorithms, their implementation, and their application to physical problems.

The repository documents the progression of the project, from initial implementations to more advanced numerical methods and computational techniques.

---

<a href="https://stackexchange.com/users/46702143/omar-osman-mahamoud"><img src="https://stackexchange.com/users/flair/46702143.png" width="208" height="58" alt="profile for Omar Osman Mahamoud on Stack Exchange, a network of free, community-driven Q&A sites" title="profile for Omar Osman Mahamoud on Stack Exchange, a network of free, community-driven Q&A sites" /></a>
