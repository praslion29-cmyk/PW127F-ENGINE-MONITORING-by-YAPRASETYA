import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="PW127F Engine Health Monitoring", layout="wide")

# HEADER
col1, col2 = st.columns([1,5])

with col1:
    st.image("pw.png", width=140)

with col2:
    st.title("PW127F ENGINE HEALTH MONITORING")
    st.subheader("Create by Y.A. PRASETYA PUTRA")

st.markdown("---")

# AIRCRAFT INFORMATION
col1,col2,col3,col4 = st.columns(4)

date = col1.date_input("DATE")
aircraft = col2.text_input("AIRCRAFT REG")
engine = col3.text_input("ENGINE NUMBER")
route = col4.text_input("ROUTE")

st.markdown("---")

cycle = st.number_input("NUMBER OF CYCLE",1,20,10)

# DATA STORAGE
itt_list=[]
nh_list=[]
ff_list=[]
cycle_list=[]

# LOOP PER CYCLE
for i in range(cycle):

    st.subheader(f"CYCLE {i+1}")

    tab1,tab2,tab3 = st.tabs([
        "START CONDITION",
        "GROUND IDLE",
        "FLIGHT POWER"
    ])

# =====================
# CONDITION 1 START
# =====================

    with tab1:

        itt_start = st.number_input(f"ITT START °C CYCLE {i+1}",0.0,1200.0)

        if itt_start < 900:
            st.success("🟢 NORMAL")

        elif itt_start < 950:
            st.warning("🟡 HIGH START TEMP")
            st.write("Maintenance Recommendation : Inspect fuel nozzle and starter system")

        else:
            st.error("🔴 OVER LIMIT")
            st.write("Maintenance Recommendation : Perform hot section inspection / borescope")

# =====================
# CONDITION 2 GROUND IDLE
# =====================

    with tab2:

        tq = st.number_input(f"TQ % CYCLE {i+1}",0.0,100.0)
        np = st.number_input(f"NP % CYCLE {i+1}",0.0,110.0)
        itt_idle = st.number_input(f"ITT °C CYCLE {i+1}",0.0,900.0)
        nh_idle = st.number_input(f"NH % CYCLE {i+1}",0.0,110.0)
        oilp = st.number_input(f"OIL PRESS PSI CYCLE {i+1}",0.0,100.0)
        oilt = st.number_input(f"OIL TEMP °C CYCLE {i+1}",0.0,120.0)

        alerts=[]

        if tq > 6:
            alerts.append("Check torque calibration / propeller drag")

        if np > 71:
            alerts.append("Inspect propeller governor")

        if itt_idle > 280:
            alerts.append("Check compressor efficiency")

        if nh_idle > 80:
            alerts.append("Possible compressor degradation")

        if oilp < 40 or oilp > 60:
            alerts.append("Inspect oil pump / regulator")

        if oilt > 80:
            alerts.append("Check oil cooler")

        if len(alerts)==0:
            st.success("🟢 NORMAL")

        elif len(alerts)<=2:
            st.warning("🟡 PARAMETER APPROACHING LIMIT")

        else:
            st.error("🔴 MULTIPLE LIMIT EXCEED")

        for a in alerts:
            st.write("Maintenance Recommendation :",a)

# =====================
# CONDITION 3 FLIGHT POWER
# =====================

    with tab3:

        tq = st.number_input(f"TQ POWER % CYCLE {i+1}",0.0,120.0)
        np = st.number_input(f"NP POWER % CYCLE {i+1}",0.0,110.0)
        itt = st.number_input(f"ITT POWER °C CYCLE {i+1}",0.0,900.0)
        nh = st.number_input(f"NH POWER % CYCLE {i+1}",0.0,110.0)
        nl = st.number_input(f"NL POWER % CYCLE {i+1}",0.0,110.0)
        oilp = st.number_input(f"OIL PRESS POWER PSI CYCLE {i+1}",0.0,100.0)
        oilt = st.number_input(f"OIL TEMP POWER °C CYCLE {i+1}",0.0,120.0)
        ff = st.number_input(f"FUEL FLOW kg/h CYCLE {i+1}",0.0,6000.0)

        alerts=[]

        if tq > 90:
            alerts.append("Check engine load / propeller blade condition")

        if np > 100:
            alerts.append("Inspect propeller governor")

        if itt > 740:
            alerts.append("Possible turbine efficiency degradation")

        if nh > 100.1:
            alerts.append("Check compressor performance")

        if nl > 100.2:
            alerts.append("Inspect power turbine")

        if oilp < 40 or oilp > 65:
            alerts.append("Lubrication system inspection required")

        if oilt > 80:
            alerts.append("Check oil cooler efficiency")

        if len(alerts)==0:
            st.success("🟢 NORMAL")

        elif len(alerts)<=2:
            st.warning("🟡 PARAMETER APPROACHING LIMIT")

        else:
            st.error("🔴 MULTIPLE LIMIT EXCEED")

        for a in alerts:
            st.write("Maintenance Recommendation :",a)

        # SAVE DATA FOR TREND GRAPH
        itt_list.append(itt)
        nh_list.append(nh)
        ff_list.append(ff)
        cycle_list.append(i+1)

# =========================
# TREND MONITORING GRAPH
# =========================

st.markdown("---")
st.header("ENGINE TREND MONITORING")

df = pd.DataFrame({
    "Cycle":cycle_list,
    "ITT":itt_list,
    "NH":nh_list,
    "Fuel Flow":ff_list
})

# ITT GRAPH
fig1 = px.line(df, x="Cycle", y="ITT", markers=True, title="ITT Trend")
st.plotly_chart(fig1)

# NH GRAPH
fig2 = px.line(df, x="Cycle", y="NH", markers=True, title="NH Trend")
st.plotly_chart(fig2)

# FUEL FLOW GRAPH
fig3 = px.line(df, x="Cycle", y="Fuel Flow", markers=True, title="Fuel Flow Trend")
st.plotly_chart(fig3)

st.markdown("---")

# PRINT BUTTON
st.button("PRINT REPORT")