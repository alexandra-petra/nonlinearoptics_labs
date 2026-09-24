# Stochastic Two-Level Quantum System Simulator (Monte Carlo Approach) 🖥️⚛️

## 📌 Project Overview
This project presents a high-fidelity **Digital Twin** of a two-level atomic system interacting with a resonant optical pumping source, the source could be found at https://phet.colorado.edu/en/simulations/lasers. Built using a discrete-time **Monte Carlo (Stochastic) approach**, the simulator models quantum transitions (absorption, spontaneous emission, and stimulated emission) governed by Einstein coefficients.

The primary goal of this software is to benchmark stochastic state-space trajectories against steady-state rate equations and verify the thermodynamic limitations of two-level laser mediums.

## 🔬 Physics & Data Logic
The core engine simulates an individual atom as a discrete-time **Markov Chain** with two distinct energy states (\(S_1\): Ground, \(S_2\): Excited). 

By enforcing the fundamental quantum symmetry of Einstein coefficients (\(B_{12} = B_{21}\)), the simulator demonstrates that under an infinitely strong pumping field, the macro-population converges strictly to a **50/50 steady-state equilibrium**. This numerically proves why population inversion (\(\Delta N > 0\)) is fundamentally impossible in two-level laser configurations, necessitating a shift to 3- or 4-level architectures.

### Simulated Quantum Processes:
1. **Absorption (\(S_1 \rightarrow S_2\)):** Probability scaling linearly with pump intensity.
2. **Spontaneous Emission (\(S_2 \rightarrow S_1\)):** Decoupled decay controlled by the natural upper-state lifetime (\(\tau\)).
3. **Stimulated Emission (\(S_2 \rightarrow S_1\)):** Induced coherent decay, symmetric to the absorption cross-section (\(B_{21} = B_{12}\)).

## 🛠️ Key Data Features
- **Deterministic vs Stochastic Convergence:** Proves that at \(N = 10,000\) time-steps, statistical fluctuations smooth out, matching the exact probability distribution observed in legacy PhET Java-based hardware models.
- **State Logs & Telemetry:** Computes `pct_state_1` (macroscopic level population percentage) on the fly.
- **Scalable State-Space:** The algorithm architecture allows seamless expansion to multi-level systems (e.g., 3-level Ruby or 4-level Nd:YAG) by simply injecting additional conditional probability matrices into the time loop.
