import numpy as np
import pandas as pd
import os

# Load book numbers for verification
def load_book_numbers():
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'book_numbers.csv')
    return pd.read_csv(data_path).set_index('Metric')

BOOK_DATA = load_book_numbers()

def calculate_offshore_cost(L, D, protocol_offset=0):
    """
    Equation 4.5: The Mathematical Tragedy of the Extension Cord
    C_offshore(L, D) = c0 + cL*L + cD*D^2 + cint*L*ln(D + 1) + delta_protocol
    
    L: Distance offshore (km)
    D: Water depth (m)
    protocol_offset: Reduction factor (0 to 1) from MCP optimization
    """
    c0 = BOOK_DATA.loc['Offshore Cost c0', 'Value']
    cL = BOOK_DATA.loc['Offshore Cost cL', 'Value']
    cD = BOOK_DATA.loc['Offshore Cost cD', 'Value']
    cint = BOOK_DATA.loc['Offshore Cost cint', 'Value']
    
    # Base physical cost
    base_cost = c0 + cL * L + cD * (D**2) + cint * L * np.log(D + 1)
    
    # Apply protocol dividend (reduction)
    effective_cost = base_cost * (1 - protocol_offset)
    
    return base_cost, effective_cost

def calculate_agp_capacity_unlock(base_capacity, mcp_factor, dlr_gain):
    """
    Section 4.3.1 & Figure 4.1: AGP Capacity Unlock
    Effective Capacity = base_capacity * (1 + mcp_factor + dlr_gain)
    """
    effective_capacity = base_capacity * (1 + mcp_factor + dlr_gain)
    return effective_capacity

def copper_vs_code_tradeoff(target_capacity_gw, copper_cost_per_gw=200, code_cost_per_gw=20):
    """
    Section 4.3.1: Virtual Transmission Lines (VTL)
    Compares physical buildout (Copper) vs. MCP-enabled optimization (Code).
    Default values based on "10% of the cost" claim.
    """
    physical_cost = target_capacity_gw * copper_cost_per_gw
    digital_cost = target_capacity_gw * code_cost_per_gw
    
    savings = physical_cost - digital_cost
    return physical_cost, digital_cost, savings

def calculate_material_reduction(base_demand_kt, protocol_offset_pct):
    """
    Table A.4: Material Ledger and Protocol Offset
    """
    reduction = base_demand_kt * (protocol_offset_pct / 100)
    sovereign_demand = base_demand_kt - reduction
    return reduction, sovereign_demand

def get_extension_cord_tragedy_surface(L_range, D_range):
    """
    Generates data for Figure 4.2: The Offshore Cost Abyss
    """
    L, D = np.meshgrid(L_range, D_range)
    base_costs = np.zeros_like(L)
    optimized_costs = np.zeros_like(L)
    
    max_offset = BOOK_DATA.loc['Protocol Cost Offset', 'Value'] / 100
    
    for i in range(L.shape[0]):
        for j in range(L.shape[1]):
            base, opt = calculate_offshore_cost(L[i,j], D[i,j], protocol_offset=max_offset)
            base_costs[i,j] = base
            optimized_costs[i,j] = opt
            
    return L, D, base_costs, optimized_costs
