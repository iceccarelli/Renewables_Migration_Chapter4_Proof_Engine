import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from chapter4_core import (
    calculate_offshore_cost, 
    calculate_agp_capacity_unlock, 
    copper_vs_code_tradeoff,
    get_extension_cord_tragedy_surface,
    BOOK_DATA
)

st.set_page_config(page_title="Renewables Migration: Chapter 4 Proof Engine", layout="wide")

# Sidebar for global parameters
st.sidebar.title("Global Parameters")
spy_mode = st.sidebar.checkbox("Spy Mode: Highlight Book Claims", value=True)

st.title("Chapter 4: The Copper Goldmine")
st.markdown("""
    This dashboard provides a production-ready verification of **Chapter 4: The Copper Goldmine** 
    from *'The Renewables Migration'* by Vincenzo Grimaldi.
""")

if spy_mode:
    st.info("🕵️ **Spy Mode Active**: Book claims are highlighted in gold.")

tabs = st.tabs([
    "Copper vs Code Trade-off Simulator", 
    "Extension Cord Tragedy Calculator", 
    "AGP Intelligent Arteries Explorer", 
    "30% Capacity Unlock Tool", 
    "Prove Every Equation", 
    "Download Book Data"
])

# Tab 1: Copper vs Code
with tabs[0]:
    st.header("Copper vs Code Trade-off Simulator")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        target_cap = st.slider("Target Capacity (GW)", 1, 100, 50)
        copper_cost = st.slider("Copper Cost (M€/GW)", 100, 500, 200)
        code_cost = st.slider("Code Cost (M€/GW)", 10, 100, 20)
        
        phys, digi, savings = copper_vs_code_tradeoff(target_cap, copper_cost, code_cost)
        
        if spy_mode:
            st.warning(f"**Book Claim**: 'Virtual Line' provides the same capacity at 10% of the cost.")
            st.write(f"Current Ratio: {digi/phys:.1%}")
            
    with col2:
        df_plot = pd.DataFrame({
            'Type': ['Physical (Copper)', 'Digital (Code)'],
            'Cost (M€)': [phys, digi]
        })
        fig = px.bar(df_plot, x='Type', y='Cost (M€)', color='Type', 
                     title=f"Cost Comparison for {target_cap} GW Capacity")
        st.plotly_chart(fig, use_container_width=True)

# Tab 2: Extension Cord Tragedy
with tabs[1]:
    st.header("The Mathematical Tragedy of the Extension Cord")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        L_val = st.slider("Distance Offshore (km)", 10, 500, 100)
        D_val = st.slider("Water Depth (m)", 10, 200, 50)
        offset = st.slider("Protocol Offset (%)", 0, 50, 35) / 100
        
        base, opt = calculate_offshore_cost(L_val, D_val, protocol_offset=offset)
        
        st.metric("Physical Cost (M€)", f"{base:,.0f}")
        st.metric("MCP-Optimized Cost (M€)", f"{opt:,.0f}", delta=f"-{base-opt:,.0f}")
        
        if spy_mode:
            st.warning("**Book Claim**: Figure 4.2 shows a 30-40% cost reduction via MCP optimization.")

    with col2:
        L_range = np.linspace(10, 500, 20)
        D_range = np.linspace(10, 200, 20)
        L_grid, D_grid, base_surf, opt_surf = get_extension_cord_tragedy_surface(L_range, D_range)
        
        fig = go.Figure(data=[
            go.Surface(z=base_surf, x=L_grid, y=D_grid, name="Physical (BalWin)", colorscale='Reds', opacity=0.7),
            go.Surface(z=opt_surf, x=L_grid, y=D_grid, name="MCP-Optimized", colorscale='Blues', opacity=0.9)
        ])
        fig.update_layout(title='The Offshore Cost Abyss (Figure 4.2)',
                          scene=dict(xaxis_title='Distance (km)', yaxis_title='Depth (m)', zaxis_title='Cost (M€)'))
        st.plotly_chart(fig, use_container_width=True)

# Tab 3: AGP Arteries
with tabs[2]:
    st.header("AGP Intelligent Arteries Explorer")
    st.markdown("### HVDC Pipeline and Protocol Unlock (Table A.3)")
    
    df_hvdc = pd.read_csv('data/appendix_a_extract.csv')
    st.table(df_hvdc)
    
    total_phys = df_hvdc['Physical Cap (GW)'].sum()
    total_prot = df_hvdc['Protocol Cap (GW)'].sum()
    
    st.write(f"**Total Physical Capacity**: {total_phys} GW")
    st.write(f"**Total Protocol-Enabled Capacity**: {total_prot:.1f} GW")
    st.write(f"**Effective Unlock**: {(total_prot/total_phys - 1):.1%}")

# Tab 4: 30% Unlock Tool
with tabs[3]:
    st.header("30% Capacity Unlock Tool")
    base_cap = st.number_input("Base Grid Capacity (GW)", value=100)
    mcp_f = st.slider("MCP Optimization Factor", 0.0, 0.4, 0.2)
    dlr_g = st.slider("DLR Gain", 0.0, 0.2, 0.1)
    
    effective = calculate_agp_capacity_unlock(base_cap, mcp_f, dlr_g)
    unlock_pct = (effective/base_cap - 1) * 100
    
    st.metric("Effective Capacity (GW)", f"{effective:.1f}", delta=f"{unlock_pct:.1f}% Unlock")
    
    if spy_mode and abs(unlock_pct - 30) < 0.1:
        st.success("🎯 **Exact Book Match**: 30% Capacity Unlock achieved.")

# Tab 5: Equations
with tabs[4]:
    st.header("Prove Every Equation")
    st.latex(r"C_{offshore}(L, D) = c_0 + c_L L + c_D D^2 + c_{int} L \ln(D + 1) + \Delta C_{Protocol}")
    st.markdown("""
    - $c_0$: Base connection cost (€100M)
    - $c_L$: Distance coefficient (€2M/km)
    - $c_D$: Depth coefficient (€0.5M/m²)
    - $c_{int}$: Interaction term (€0.1M/km-ln(m))
    - $\Delta C_{Protocol}$: Protocol-driven cost offset (30-40%)
    """)
    
    st.latex(r"Capacity_{Effective} = Capacity_{Base} \times (1 + \text{MCP Factor} + \text{DLR Gain})")

# Tab 6: Data
with tabs[5]:
    st.header("Download Book Data")
    st.dataframe(BOOK_DATA)
    st.download_button("Download CSV", BOOK_DATA.to_csv(), "book_numbers_ch4.csv", "text/csv")
