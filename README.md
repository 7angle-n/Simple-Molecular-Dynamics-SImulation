# Simple Molecular Dynamics Simulation in Python

This project implements a **basic Molecular Dynamics (MD) simulation** from scratch using pure Python. The simulation models the motion of particles interacting through the **Lennard-Jones (LJ) potential**, integrated in time using the **Velocity Verlet algorithm**, based on **Newton’s laws of motion**.

The system is simulated in a **3D periodic box** using the **minimum image convention**, and particle motion is visualized in real time.

---

## Features

- 3D Molecular Dynamics simulation
- Lennard-Jones interatomic potential
- Velocity Verlet time integration
- Periodic boundary conditions
- Minimum image convention
- Randomized initial velocities with zero net momentum
- Real-time 3D animation using Matplotlib

---

<img width="787" height="711" alt="Screenshot 2026-02-07 194903" src="https://github.com/user-attachments/assets/441a0f44-f831-4483-a521-852199d229e3" />



## Physical Model

- **Equations of Motion**  
  Newton’s second law:  
  \[
  m \frac{d^2 \mathbf{r}}{dt^2} = \mathbf{F}
  \]

- **Interatomic Potential**  
  Lennard-Jones potential:
  \[
  U(r) = 4\epsilon \left[ \left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6 \right]
  \]

- **Force Calculation**
  \[
  \mathbf{F}(r) = -\nabla U(r)
  \]

- **Time Integration**  
  Velocity Verlet algorithm is used for stable and energy-conserving integration.

---

## Simulation Parameters

| Parameter | Description |
|---------|-------------|
| `N` | Number of particles |
| `ρ` | Number density |
| `L` | Simulation box length |
| `dt` | Time step |
| `σ` | Lennard-Jones length scale |
| `ε` | Lennard-Jones energy scale |
| `m` | Particle mass |

All quantities are expressed in **reduced Lennard-Jones units**.

---

## Initialization

- Particles are placed on a cubic lattice to avoid overlap.
- Initial velocities are sampled from a Gaussian distribution corresponding to a target temperature.
- Center-of-mass velocity is removed to ensure momentum conservation.

---

## Requirements

- Python 3.x
- NumPy
- Matplotlib

Install dependencies using:
```bash
pip install numpy matplotlib
