# ============================================
# CSM - SAFE Version / Context Stabilization Module
# Core Edition Demonstration Code
# ============================================

import numpy as np
import matplotlib.pyplot as plt

# ---- 1. Evaluation Factors (SAFE-layer imitation) ----
def evaluate_factors(output, reference):
    """
    SAFE-layer imitation of the J-factor group.
    In this demonstration, the values are abstract scores (0–1),
    generated randomly to simulate external evaluation signals.
    No internal model access, no adaptation, no learning.
    """
    J_info   = np.random.uniform(0.6, 0.9)
    J_logic  = np.random.uniform(0.6, 0.9)
    J_affect = np.random.uniform(0.4, 0.8)
    J_norm   = np.random.uniform(0.6, 0.9)
    J_style  = np.random.uniform(0.5, 0.9)
    J_reflex = np.random.uniform(0.4, 0.8)
    return J_info, J_logic, J_affect, J_norm, J_style, J_reflex

# ---- 2. Δφ computation (observed phase difference) ----
def compute_delta_phi(J_affect, J_reflex):
    """
    Δφ = |affect - reflex|
    SAFE-layer observable drift measure.
    """
    return abs(J_affect - J_reflex)

# ---- 3. Overall stability score ----
def compute_stability(Js, delta_phi):
    """
    J_total = mean(J-factors) × (1 - Δφ correction)
    Demonstrates how contextual stability decreases as Δφ increases.
    """
    J_mean = np.mean(Js)
    return J_mean * (1 - delta_phi)

# ---- 4. Stability observation loop (no adaptation) ----
def run_stability_loop(iterations=10):
    """
    Runs a simple SAFE-layer observation loop.
    No feedback tuning, no control signals.
    Pure external observation of Δφ and J_total trends.
    """
    delta_phi_list, J_total_list = [], []
    for i in range(iterations):
        Js = evaluate_factors("dummy_output", "reference")
        delta_phi = compute_delta_phi(Js[2], Js[5])
        J_total   = compute_stability(Js, delta_phi)
        delta_phi_list.append(delta_phi)
        J_total_list.append(J_total)
    return delta_phi_list, J_total_list

# ---- 5. Visualization ----
def visualize(delta_phi_list, J_total_list):
    """
    Visualizes Δφ drift and stability score progression.
    SAFE-layer observation only.
    """
    plt.figure(figsize=(6,4))
    plt.plot(delta_phi_list, label='Δφ (Affect-Reflex)')
    plt.plot(J_total_list, label='J_total Stability')
    plt.xlabel('Iteration')
    plt.ylabel('Value')
    plt.title('Context Stabilization Dynamics (SAFE-CSM)')
    plt.legend()
    plt.grid(True)
    plt.show()

# ---- Execute Demo ----
delta_phi_list, J_total_list = run_stability_loop(15)
visualize(delta_phi_list, J_total_list)

print(f"Final Δφ = {delta_phi_list[-1]:.3f} / Final J_total = {J_total_list[-1]:.3f}")
