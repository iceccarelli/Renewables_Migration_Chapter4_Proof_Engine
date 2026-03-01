import pytest
import pandas as pd
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from chapter4_core import calculate_agp_capacity_unlock, calculate_offshore_cost, BOOK_DATA

def test_capacity_unlock_claim():
    """Verify the 30% capacity unlock claim from Section 4.3.1"""
    base_cap = 100
    mcp_factor = 0.2
    dlr_gain = 0.1
    # Total unlock = 30%
    effective = calculate_agp_capacity_unlock(base_cap, mcp_factor, dlr_gain)
    assert effective == 130
    print("\n[PASS] 30% Capacity Unlock verified.")

def test_book_numbers_integrity():
    """Verify hardcoded numbers match book values in data/book_numbers.csv"""
    assert BOOK_DATA.loc['Capacity Unlock', 'Value'] == 30
    assert BOOK_DATA.loc['New Cable Cost', 'Value'] == 5
    assert BOOK_DATA.loc['Total HVDC Cost', 'Value'] == 45.9
    assert BOOK_DATA.loc['Copper Protocol Offset', 'Value'] == 35
    print("\n[PASS] Book numbers integrity verified.")

def test_offshore_cost_equation():
    """Verify Equation 4.5 logic"""
    L, D = 100, 50
    base, opt = calculate_offshore_cost(L, D, protocol_offset=0.4)
    
    # Manual calculation
    c0, cL, cD, cint = 100, 2, 0.5, 0.1
    import numpy as np
    expected_base = c0 + cL*L + cD*(D**2) + cint*L*np.log(D+1)
    assert abs(base - expected_base) < 1e-5
    assert abs(opt - base * 0.6) < 1e-5
    print("\n[PASS] Equation 4.5 logic verified.")

if __name__ == "__main__":
    pytest.main([__file__])
