import matplotlib.pyplot as plt
import numpy as np
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from chapter4_core import get_extension_cord_tragedy_surface

def generate_figure_4_2():
    """Reproduces Figure 4.2: The Offshore Cost Abyss"""
    L_range = np.linspace(10, 500, 50)
    D_range = np.linspace(10, 200, 50)
    L, D, base, opt = get_extension_cord_tragedy_surface(L_range, D_range)
    
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Plot surfaces
    ax.plot_surface(L, D, base, cmap='Reds', alpha=0.5, label='Physical (BalWin)')
    ax.plot_surface(L, D, opt, cmap='Blues', alpha=0.8, label='MCP-Optimized')
    
    ax.set_xlabel('Distance Offshore (km)')
    ax.set_ylabel('Water Depth (m)')
    ax.set_zlabel('Cost (M€)')
    ax.set_title('Figure 4.2: The Offshore Cost Abyss')
    
    plt.savefig('plots/stability_surface_3d.png') # Reusing name for consistency with Ch1/2 if needed
    plt.savefig('plots/extension_cord_tragedy.png')
    print("[PASS] Figure 4.2 generated.")

def generate_copper_vs_code():
    """Reproduces Figure 4.2 Trade-off (2D view)"""
    cap = np.linspace(1, 100, 100)
    phys = cap * 200
    digi = cap * 20
    
    plt.figure(figsize=(10, 6))
    plt.plot(cap, phys, 'r-', label='Physical (Copper)')
    plt.plot(cap, digi, 'b-', label='Digital (Code)')
    plt.fill_between(cap, digi, phys, color='gray', alpha=0.2, label='Protocol Dividend')
    
    plt.xlabel('Target Capacity (GW)')
    plt.ylabel('Total Cost (M€)')
    plt.title('Copper vs. Code Trade-off (Figure 4.2)')
    plt.legend()
    plt.grid(True)
    
    plt.savefig('plots/copper_vs_code_tradeoff.png')
    print("[PASS] Copper vs Code trade-off plot generated.")

if __name__ == "__main__":
    os.makedirs('plots', exist_ok=True)
    generate_figure_4_2()
    generate_copper_vs_code()
