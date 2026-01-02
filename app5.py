import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import plotly.graph_objects as go
import base64
import pandas as pd

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="⚡ Fault Tools — Simulator + Editable Study",
    page_icon="⚡",
    layout="wide"
)

# ================== LOCAL BACKGROUND VIDEO ==================
def add_local_bg_video(video_path):
    try:
        with open(video_path, "rb") as video_file:
            video_bytes = video_file.read()
            video_base64 = base64.b64encode(video_bytes).decode()

        st.markdown(
            f"""
            <style>
            .stApp {{
                background: none;
            }}
            .video-bg {{
                position:fixed;
                right: 0;
                bottom: 0;
                min-width: 100%;
                min-height: 100%;
                z-index: -1;   
                opacity: 0.35; 
            }}
            </style>
            <video autoplay muted loop class="video-bg">
                <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
            </video>
            """,
            unsafe_allow_html=True
        )
    except Exception as e:
        st.caption(f"(Background video not loaded: {e})")

# 👉 Update the path below to your local video file if needed
add_local_bg_video(r"C:\AQSAAPP\6755152-uhd_2160_3840_25fps.mp4")

# ================== TITLE ==================
st.markdown(
    "<h1 style='text-align:center; color:white;'>⚡ Fault Detection & Protection — Suite</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<h3 style='text-align:center; color:#FFD700;'>Two tools in one app: Basic Simulator + Editable Symmetrical Components Study</h3>",
    unsafe_allow_html=True
)
st.write("---")

# ================== TABS ==================
tab1, tab2 = st.tabs(["🧪 Simulator (Basic)", "🧮 Editable Study (Symmetrical Components)"])

# ================================================================
# TAB 1 — BASIC SIMULATOR (from your main code, names & keys de-duped)
# ================================================================
with tab1:
    st.subheader("🔍 Fault Detection & Protection Simulator")

    # ----- Sidebar Inputs (scoped to Tab 1) -----
    st.sidebar.header("📊 Input Parameters — Basic Simulator")
    R = st.sidebar.number_input("Line Resistance (p.u.)", 0.0, 1.0, 0.1, key="b_R")
    X = st.sidebar.number_input("Line Reactance (p.u.)", 0.0, 2.0, 0.3, key="b_X")
    fault_type_basic = st.sidebar.selectbox("Select Fault Type", ["LG", "LL", "LLG", "LLL", "LLLG"], key="b_fault_type")
    fault_loc = st.sidebar.slider("Fault Location (%)", 0, 100, 50, key="b_fault_loc")

    st.sidebar.header("⚙️ System Base Parameters — Basic")
    base_MVA = st.sidebar.number_input("Base MVA", 1.0, 2000.0, 100.0, key="b_base_MVA")   # in MVA
    base_kV = st.sidebar.number_input("Base Voltage (kV)", 1.0, 500.0, 11.0, key="b_base_kV")  # in kV

    # Convert to SI units
    Sbase = base_MVA * 1e6   # VA
    Vbase = base_kV * 1e3    # V

    # Base values
    Zbase_ohm = (Vbase ** 2) / Sbase if Sbase else np.nan
    Ibase_A = Sbase / (np.sqrt(3) * Vbase) if Vbase else np.nan

    # Show calculated base values
    with st.expander("📊 Calculated Base Values"):
        col1, col2, col3 = st.columns(3)
        col1.metric("Base Power (Sbase)", f"{base_MVA:.2f} MVA")
        col2.metric("Base Voltage (Vbase)", f"{base_kV:.2f} kV")
        col3.metric("Base Current (Ibase)", f"{Ibase_A:.2f} A")

    # ----- Calculation -----
    Z = complex(R, X)
    If = 1 / abs(Z) if abs(Z) > 0 else np.inf

    c1, c2, c3 = st.columns(3)
    c1.metric("⚡ Short-Circuit Current (p.u.)", f"{If:.2f}")
    c2.metric("📍 Fault Location", f"{fault_loc}%")
    c3.metric("⚙️ Fault Type", fault_type_basic)

    st.write("---")

    # ----- Fault Visualization -----
    st.subheader("🖼️ Fault Visualization")

    if fault_type_basic == "LG":
        st.image("lg_fault.png", caption="Single Line to Ground Fault")
        with st.expander("Explanation :"):
            st.markdown(
                """
       ##### -> A Single Line to Ground fault occurs when one phase conductor comes in contact with the ground or grounded equipment. It is the most common fault type in power systems (approx. 65-70% of all faults).
       """
            )
        with st.expander("Examples : "):
            st.markdown(
                """
       ##### -> Tree branch falls on a distribution line in rainy weather, causing Phase-A conductor to touch the ground.  
        """
            )
    elif fault_type_basic == "LL":
        st.image("ll_fault.png", caption="Line to Line Fault")
        with st.expander("Explanation :"):
            st.markdown(
                """
       ##### -> This occurs when two phase conductors come into contact with each other.  
       """
            )
        with st.expander("Examples : "):
            st.markdown(
                """
       ##### -> During a storm, two overhead conductors clash due to strong winds.  
                """
            )
    elif fault_type_basic == "LLG":
        st.image("llg_fault.png", caption="Double Line to Ground Fault")
        with st.expander("Explanation :"):
            st.markdown(
                """
       ##### -> Occurs when two phase conductors simultaneously touch the ground.  
       """
            )
        with st.expander("Examples : "):
            st.markdown(
                """
       ##### -> In an underground system, water leakage damages insulation, causing Phase-B and Phase-C to short to ground.  
                """
            )
    elif fault_type_basic == "LLL":
        st.image("lll_fault.png", caption="Three Phase Fault")
        with st.expander("Explanation :"):
            st.markdown(
                """
       ##### -> A balanced fault involving all three phases short-circuited together.  
       """
            )
        with st.expander("Examples : "):
            st.markdown(
                """
       ##### -> Generator winding insulation fails → all three phases short together.  
                """
            )
    else:
        st.image("lllg_fault.png", caption="Three Phase to Ground Fault")
        with st.expander("Explanation :"):
            st.markdown(
                """
       ##### -> The most extreme type of fault where all three phase conductors come in contact with ground.  
       """
            )
        with st.expander("Examples : "):
            st.markdown(
                """
       ##### -> Transformer bushing failure shorts all three phases to ground.  
                """
            )

    st.write("---")

    # ----- Simple Network Diagram -----
    st.subheader("📡 Simple Network Fault Diagram")

    # Define network (6-bus system)
    G1 = nx.Graph()
    G1.add_edges_from([(1, 2), (2, 3), (3, 4), (2, 5), (5, 6)])
    pos1 = nx.spring_layout(G1, seed=42)

    # Choose faulty bus
    fault_bus_basic = st.selectbox("⚡ Select Faulty Bus", [1, 2, 3, 4, 5, 6], index=1, key="b_fault_bus")

    # Fault severity scaling
    severity = {"LG": 0.8, "LL": 0.95, "LLG": 1.0, "LLL": 1.2, "LLLG": 1.3}
    k_fault = severity.get(fault_type_basic, 1.0)

    # Fault current in Amps
    Z_pu = complex(R, X)
    If_pu = 1 / abs(Z_pu) if abs(Z_pu) > 0 else np.inf
    If_A = round(If_pu * k_fault * Ibase_A, 2)

    # Highlight nodes + edges
    node_colors = ["red" if n == fault_bus_basic else "skyblue" for n in G1.nodes()]
    edge_colors = ["crimson" if fault_bus_basic in edge else "gray" for edge in G1.edges()]
    edge_widths = [3 if fault_bus_basic in edge else 1 for edge in G1.edges()]

    # Draw diagram
    fig, ax = plt.subplots(figsize=(7, 5))
    nx.draw(G1, pos1, with_labels=True, node_color=node_colors, node_size=1500,
            edge_color=edge_colors, width=edge_widths, font_weight="bold", ax=ax)
    plt.title(f"Fault: {fault_type_basic} at Bus {fault_bus_basic} | If ≈ {If_A:,.0f} A", fontsize=12)
    ax.axis("off")
    st.pyplot(fig)
    

    # ---- Explanation function (moved inside Tab 1 & fixed indentation) ----
    def fault_explanation(fault_type, bus, fault_current):
        fault_loc_map = {
            "LG": "Single Line-to-Ground (LG) fault occurs when one phase comes in contact with ground.",
            "LL": "Line-to-Line (LL) fault occurs when two phases are short-circuited.",
            "LLG": "Double Line-to-Ground (LLG) fault happens when two phases come in contact with ground.",
            "LLL": "Three-phase (LLL) fault is the most severe fault, involving all three phases short-circuited.",
            "LLLG": "Three-phase-to-ground (LLLG) fault occurs when all three phases are shorted to ground.",
        }

        explanation = f"""
    ### ⚡ Fault Representation in 6-Bus Network  

    - The diagram represents a **6-bus power system network**.  
    - A **{fault_type} fault** is applied at **Bus {bus}**, with fault current ≈ **{fault_current:,.2f} A**.  
    - {fault_loc_map.get(fault_type, '')}  
    - The **red bus (Bus {bus})** indicates the fault location.  
    - The **red transmission lines** show **higher current flow** towards the fault point.  
    - Neighboring buses connected to Bus {bus} are more affected, while distant buses remain less impacted.  
    - This visualization helps to **locate the fault** and understand **how current distributes** across the network.  
    """
        return explanation

    with st.expander("Explanation : "):
        st.markdown(
            fault_explanation(fault_type_basic, fault_bus_basic, round(If_A, 2))
        )
    st.write("---")
    

    # ----- Relay Timeline (static reference; renamed vars to avoid collision) -----
    st.subheader("⏱ Relay Tripping Sequence")

    relay_times = {
        "LG":   (0.15, 0.40),   # Single line fault, not too severe
        "LL":   (0.18, 0.45),   # Line-to-line, more severe than LG
        "LLG":  (0.20, 0.48),   # Double line-to-ground, moderate severe
        "LLL":  (0.08, 0.30),   # 3-phase fault, very severe
        "LLLG": (0.07, 0.28)    # 3-phase-to-ground, most severe
    }

    t_primary2, t_backup2 = relay_times.get(fault_type_basic, (0.1, 0.3))

    time_vals = [t_primary2, t_backup2]
    relays = ["Primary Relay", "Backup Relay"]

    fig_bar2 = go.Figure()
    fig_bar2.add_trace(go.Bar(
        x=time_vals,
        y=relays,
        orientation='h',
        marker=dict(color=['#FF4C4C', '#FFA500']),
        text=[f"{t_primary2:.2f} s", f"{t_backup2:.2f} s"],
        textposition="auto"
    ))
    fig_bar2.update_layout(
        title=f"Relay Operation Timeline for {fault_type_basic} Fault",
        xaxis_title="Time (s)",
        yaxis_title="Relays",
        template="plotly_dark"
    )
    st.plotly_chart(fig_bar2, use_container_width=True)

    st.write("---")
    st.subheader("⏱ Protective Relay Coordination Timeline")
    st.image("relay_tripping_sequence_labeled.png", caption="Primary VS Backup Relay Comparison ")
    with st.expander("Explanation :"):
        st.markdown("""
### 📊 Definition of the Relay Tripping Sequence Chart  

- The chart illustrates the **tripping times of Primary and Backup relays** for different types of faults (LG, LL, LLG, LLL, LLLG).  
- **Primary relay** operates very quickly (0.07–0.20 s) to clear the fault immediately.  
- **Backup relay** operates with a delay (0.28–0.48 s) to act only if the Primary relay fails.  
- **Severe faults (LLL, LLLG)** are cleared fastest, while less severe faults (LG, LL, LLG) take slightly longer.  
- This time delay ensures **proper relay coordination** and prevents both relays from tripping simultaneously.  
""")

    st.write("---")
    # ================== PROTECTION: Coordination + Fault Clearing ==================
    
    st.subheader("🛡 Protection Coordination & Fault Clearing")

    # ---- Sidebar settings for protection ----
    st.sidebar.header("🛡 Protection Settings — Basic")
    curve = st.sidebar.selectbox(
        "Time-Current Curve",
        ["IEC Normal Inverse", "IEC Very Inverse", "IEC Extremely Inverse", "Definite Time"],
        index=0,
        key="prot_curve",
    )

    # Defaults: pickup ~ 0.6×IbaseA on Primary (more sensitive), Backup a bit higher (less sensitive)
    Ip_primary = st.sidebar.number_input("Primary Pickup (A)", min_value=0.1, value=float(max(0.1, 0.60*Ibase_A)), step=1.0, key="prot_Ip1")
    Ip_backup  = st.sidebar.number_input("Backup  Pickup (A)", min_value=0.1, value=float(max(0.1, 0.80*Ibase_A)), step=1.0, key="prot_Ip2")

    TMS_primary = st.sidebar.number_input("Primary TMS", min_value=0.01, value=0.10, step=0.01, key="prot_tms1")
    TMS_backup  = st.sidebar.number_input("Backup  TMS", min_value=0.01, value=0.20, step=0.01, key="prot_tms2")

    coord_margin = st.sidebar.number_input("Coordination Margin Δt (s)", min_value=0.00, value=0.20, step=0.01, help="Backup must be ≥ Primary + Δt", key="prot_margin")
    cb_clear = st.sidebar.number_input("Breaker Interrupting Time (s)", min_value=0.00, value=0.05, step=0.01, help="Trip to arc extinction", key="prot_cb")

    def_time_set = st.sidebar.number_input("Definite Time (s)", min_value=0.00, value=0.30, step=0.01, key="prot_def") if curve=="Definite Time" else None
    primary_fail = st.sidebar.checkbox("Simulate Primary Failure", value=False, help="If checked, backup clears the fault", key="prot_fail")

    # ---- IEC/Definite-time trip equations ----
    def calc_trip_time(I, Ip, curve_name, TMS, def_t=None):
        M = I / max(Ip, 1e-9)  # current multiple
        if M <= 1.0:
            return None  # won't operate
        if curve_name == "IEC Normal Inverse":
            t = TMS * (0.14 / (pow(M, 0.02) - 1.0))
        elif curve_name == "IEC Very Inverse":
            t = TMS * (13.5 / (M - 1.0))
        elif curve_name == "IEC Extremely Inverse":
            t = TMS * (80.0 / (pow(M, 2.0) - 1.0))
        else:  # Definite Time
            t = float(def_t if def_t is not None else 0.3)
        return max(t, 0.0)

    # Fault current magnitude already computed above: If_A (Amps)
    t1_raw = calc_trip_time(If_A, Ip_primary, curve, TMS_primary, def_time_set)
    t2_raw = calc_trip_time(If_A, Ip_backup,  curve, TMS_backup,  def_time_set)

    # Ensure proper coordination (backup not earlier than primary + margin) if both operate
    t_primary = t1_raw
    t_backup  = t2_raw
    if (t_primary is not None) and (t_backup is not None):
        t_backup = max(t_backup, t_primary + coord_margin)

    # Decide who actually clears
    who_clears = None
    operates_primary = (t_primary is not None) and (not primary_fail)
    operates_backup  = (t_backup  is not None) and ((primary_fail) or (t_primary is None))

    if operates_primary:
        who_clears = "Primary"
        t_clear = t_primary + cb_clear
    elif operates_backup:
        who_clears = "Backup"
        t_clear = t_backup + cb_clear
    else:
        who_clears = "None"
        t_clear = None

    # ---- Timeline chart (Plotly) ----
    times = []
    labels = []
    colors = []

    if t_primary is not None:
        times.append(t_primary)
        labels.append("Primary Relay")
        colors.append("#FF4C4C")
    if t_backup is not None:
        times.append(t_backup)
        labels.append("Backup Relay")
        colors.append("#FFA500")

    fig_bar = go.Figure()
    if times:
        fig_bar.add_trace(go.Bar(
            x=times, y=labels, orientation="h",
            marker=dict(color=colors),
            text=[f"{t:.3f} s" for t in times],
            textposition="auto",
            hovertemplate="Relay: %{y}<br>Trip: %{x:.3f} s<extra></extra>"
        ))

        # Vertical line for clearing instant (relay trip + breaker time)
        if t_clear is not None:
            fig_bar.add_vline(x=t_clear, line_width=2, line_dash="dash", annotation_text=f"Cleared @ {t_clear:.3f}s", annotation_position="top right")

    fig_bar.update_layout(
        title=f"Relay Operation Timeline — {fault_type_basic} @ Bus {fault_bus_basic}",
        xaxis_title="Time (s)",
        yaxis_title="Relays",
        template="plotly_dark",
        bargap=0.35,
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    # ---- Operation Log ----
    M1 = If_A / max(Ip_primary,1e-9)
    M2 = If_A / max(Ip_backup, 1e-9)
    log_rows = [{
        "Fault Type": fault_type_basic,
        "Fault Bus": fault_bus_basic,
        "If (A)": round(If_A, 2),
        "Primary M (I/Ip)": round(M1, 2),
        "Primary Trip (s)": None if t_primary is None else round(t_primary, 4),
        "Backup  M (I/Ip)": round(M2, 2),
        "Backup  Trip (s)": None if t_backup  is None else round(t_backup, 4),
        "Coord Δt (s)": coord_margin if (t_primary and t_backup) else None,
        "CB Time (s)": cb_clear if (t_clear is not None) else None,
        "Cleared By": who_clears,
        "Cleared @ (s)": None if t_clear is None else round(t_clear, 4),
        "Primary Failure?": primary_fail
    }]
    st.markdown("### 📋 Relay Operation Log")
    st.dataframe(pd.DataFrame(log_rows), use_container_width=True)

    # ---- Status banner ----
    if who_clears == "Primary":
        st.success(f"✅ Fault cleared by **Primary Relay** in ~{t_clear:.3f} s (Trip {t_primary:.3f} s + CB {cb_clear:.3f} s).")
    elif who_clears == "Backup":
        reason = "Primary failure simulated" if primary_fail else "Primary did not operate"
        st.warning(f"⚠️ Fault cleared by **Backup Relay** in ~{t_clear:.3f} s (Trip {t_backup:.3f} s + CB {cb_clear:.3f} s). Reason: {reason}.")
    else:
        st.error("❌ No relay operated (I ≤ pickup or settings too high). Adjust pickups/TMS.")

    st.write("---")

    # ----- Relay Video -----
    st.subheader("🎥 Relay Demonstration Video")
    youtube_link = "https://youtu.be/6cP2UicXD0c?si=Chfu_e-IBXW4sQ_X"
    st.video(youtube_link)

    st.write("---")

    # ----- Educational Mode -----
    with st.expander("📘 Learn About Faults & Protection"):
        st.markdown(
            """
            ### ⚡ Fault Types in Power Systems  
            - 🔴 **LG Fault** → One line touches ground → High ground current  
            - 🟠 **LL Fault** → Two phases short-circuited  
            - 🟡 **LLG Fault** → Two lines + ground fault  
            - 🔵 **LLL Fault** → Balanced 3-phase fault (most severe)  
            - 🟢 **LLLG Fault** → Three-phase to ground fault  

            ### 🛡️ Protective Relays  
            - Detect **abnormal current/voltage**  
            - Initiate **circuit breaker tripping**  
            - Ensure **system stability & safety**  
            """
        )

# ================================================================
# TAB 2 — EDITABLE STUDY (your second app embedded as-is, minor tweaks)
# -------------------- TAB 2: 9-BUS EDITABLE FAULT STUDY (MULTI-FAULT) --------------------
with tab2:
    st.subheader("📡 9-Bus Fault Study — Editable (Slack / PV / PQ) — Multi-Fault (LG/LL/LLG/LLL/LLLG)")

    # -------------------- Imports --------------------
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import networkx as nx

    # -------------------- Numeric helpers --------------------
    EPS = 1e-12
    def cplx(re, im=0.0):
        return complex(float(re), float(im))
    def invz(z):
        return 0+0j if abs(z) < EPS else 1.0/z

    # 120-degree operator
    a = np.exp(1j * 2 * np.pi / 3)
    a2 = a ** 2

    def rotate_abc(vals, ref_from, ref_to):
        A, B, C = vals
        phases = {'A': 0, 'B': 1, 'C': 2}
        steps = (phases[ref_to] - phases[ref_from]) % 3
        if steps == 0:
            return A, B, C
        factor = a if steps == 1 else a2
        return A * factor, B * factor, C * factor
# current/voltage ko ek phasor (Magnitude + Angle) format
    def phasor_str(z):
        if abs(z) < EPS:
            return "0"
        mag = abs(z)
        ang = np.angle(z, deg=True)
        return f"{mag:.4f} ∠ {ang:.2f}°"

    def safe_inverse(mat, name="matrix"):
        try:
            return np.linalg.inv(mat)
        except np.linalg.LinAlgError:
            st.warning(f"⚠️ {name} is singular or ill-conditioned — using pseudo-inverse fallback.")
            return np.linalg.pinv(mat)

    # -------------------- Default 9-bus geometry & default data --------------------
    default_pos = {
        1: (-1.5, 1.0), 2: (0, 1.4), 3: (1.5, 1.0),
        4: (-1.0, 0.0), 5: (0, 0.0), 6: (1.0, 0.0),
        7: (-1.5, -1.3), 8: (0, -1.3), 9: (1.5, -1.3)
    }

    # sequence line data (example default values in pu on study base)
    line_cols = ["from", "to", "R1", "X1", "R2", "X2", "R0", "X0"]
    default_lines = [
        {"from":1,"to":4,"R1":0.0,"X1":0.0576,"R2":0.0,"X2":0.0576,"R0":0.0,"X0":0.1000},
        {"from":4,"to":5,"R1":0.017,"X1":0.092,"R2":0.017,"X2":0.092,"R0":0.020,"X0":0.200},
        {"from":5,"to":6,"R1":0.039,"X1":0.170,"R2":0.039,"X2":0.170,"R0":0.040,"X0":0.250},
        {"from":3,"to":6,"R1":0.0,"X1":0.0586,"R2":0.0,"X2":0.0586,"R0":0.0,"X0":0.1000},
        {"from":6,"to":9,"R1":0.0119,"X1":0.1008,"R2":0.0119,"X2":0.1008,"R0":0.020,"X0":0.200},
        {"from":9,"to":8,"R1":0.0,"X1":0.0625,"R2":0.0,"X2":0.0625,"R0":0.0,"X0":0.1000},
        {"from":8,"to":7,"R1":0.0085,"X1":0.0720,"R2":0.0085,"X2":0.0720,"R0":0.010,"X0":0.150},
        {"from":7,"to":2,"R1":0.032,"X1":0.161,"R2":0.032,"X2":0.161,"R0":0.040,"X0":0.250},
        {"from":2,"to":3,"R1":0.039,"X1":0.170,"R2":0.039,"X2":0.170,"R0":0.040,"X0":0.250},
    ]

    xfmr_cols = ["from","to","connection","Z1_X","Z2_X","Z0_X","Zn1_R","Zn1_X","Zn2_R","Zn2_X"]
    default_xfmrs = [
        {"from":1,"to":4,"connection":"Yg-Yg","Z1_X":0.0576,"Z2_X":0.0576,"Z0_X":0.10,"Zn1_R":0,"Zn1_X":0,"Zn2_R":0,"Zn2_X":0},
        {"from":2,"to":7,"connection":"Yg-Yg","Z1_X":0.0625,"Z2_X":0.0625,"Z0_X":0.10,"Zn1_R":0,"Zn1_X":0,"Zn2_R":0,"Zn2_X":0},
        {"from":3,"to":9,"connection":"Yg-Yg","Z1_X":0.0586,"Z2_X":0.0586,"Z0_X":0.10,"Zn1_R":0,"Zn1_X":0,"Zn2_R":0,"Zn2_X":0},
    ]

    gen_cols = ["Bus","Type","V_mag (pu)","Angle (deg)","X1","X2","X0","Rn","Xn"]
    default_gens = [
        {"Bus":1,"Type":"Slack","V_mag (pu)":1.03,"Angle (deg)":0.0,"X1":0.20,"X2":0.20,"X0":0.05,"Rn":0.0,"Xn":0.0},
        {"Bus":2,"Type":"PV","V_mag (pu)":1.01,"Angle (deg)":-2.0,"X1":0.25,"X2":0.25,"X0":0.06,"Rn":0.0,"Xn":0.0},
        {"Bus":3,"Type":"PV","V_mag (pu)":1.02,"Angle (deg)":1.5,"X1":0.30,"X2":0.30,"X0":0.07,"Rn":0.0,"Xn":0.0},
    ]

    load_cols = ["Bus","P_load (MW)","Q_load (Mvar)"]
    default_loads = [
        {"Bus":4,"P_load (MW)":100.0,"Q_load (Mvar)":60.0},
        {"Bus":5,"P_load (MW)":90.0,"Q_load (Mvar)":40.0},
        {"Bus":6,"P_load (MW)":120.0,"Q_load (Mvar)":80.0},
    ]

    # ============================ UI: Study & Base ============================
    st.markdown("---")
    st.markdown("### ⚙️ Study & Base Settings")
    colA, colB, colC = st.columns([1,1,1])
    with colA:
        Vbase_kV = st.number_input("Vbase (kV L-L)", value=11.0, min_value=0.1, step=0.1)
    with colB:
        Sbase_MVA = st.number_input("Sbase (MVA)", value=100.0, min_value=0.1, step=1.0)
    with colC:
        show_units = st.checkbox("Show Amps/kV", value=True)

    Vph_base_kV = Vbase_kV / np.sqrt(3)
    Ibase_A = (Sbase_MVA * 1e6) / (np.sqrt(3) * Vbase_kV * 1e3)

    # -------------------- Bus Manager --------------------
    st.markdown("---")
    st.markdown("### 🚌 Bus Manager — Select type for each bus")
    if "bus_data_9" not in st.session_state:
        st.session_state.bus_data_9 = pd.DataFrame({
            "Bus": list(range(1,10)),
            "Type": ["Slack"] + ["PV"]*2 + ["PQ"]*6
        })
    bus_editor = st.data_editor(st.session_state.bus_data_9, num_rows="fixed", use_container_width=True, key="bus_editor_9")
    st.session_state.bus_data_9 = bus_editor

    # validate slack
    try:
        slack_count = (st.session_state.bus_data_9["Type"]=="Slack").sum()
    except Exception:
        slack_count = 0
    if slack_count != 1:
        st.error("⚠️ Please select exactly one Slack bus in Bus Manager (other buses PV or PQ).")

    # -------------------- Generators table --------------------
    st.markdown("---")
    st.markdown("### 🔋 Generators (Slack / PV) — edit or add rows")
    if "gens_df_9" not in st.session_state:
        st.session_state.gens_df_9 = pd.DataFrame(default_gens, columns=gen_cols)
    gens_df = st.data_editor(st.session_state.gens_df_9, num_rows="dynamic", use_container_width=True, key="gens_editor_9")
    st.session_state.gens_df_9 = gens_df

    # -------------------- Loads table --------------------
    st.markdown("---")
    st.markdown("### 🔌 Loads (PQ) — edit or add rows")
    if "loads_df_9" not in st.session_state:
        st.session_state.loads_df_9 = pd.DataFrame(default_loads, columns=load_cols)
    loads_df = st.data_editor(st.session_state.loads_df_9, num_rows="dynamic", use_container_width=True, key="loads_editor_9")
    st.session_state.loads_df_9 = loads_df

    # -------------------- Lines & Transformers editors --------------------
    st.markdown("---")
    st.markdown("### 🛠️ Lines (sequence impedances) — edit/add")
    if "lines_df_9" not in st.session_state:
        st.session_state.lines_df_9 = pd.DataFrame(default_lines, columns=line_cols)
    lines_df = st.data_editor(st.session_state.lines_df_9, num_rows="dynamic", use_container_width=True, key="lines_editor_9")
    st.session_state.lines_df_9 = lines_df

    st.markdown("---")
    st.markdown("### 🔁 Transformers (connection & seq reactances)")
    if "xfmrs_df_9" not in st.session_state:
        st.session_state.xfmrs_df_9 = pd.DataFrame(default_xfmrs, columns=xfmr_cols)
    try:
        xfmrs_df = st.data_editor(st.session_state.xfmrs_df_9, num_rows="dynamic", use_container_width=True, key="xfmrs_editor_9",
                                  column_config={"connection": st.column_config.SelectboxColumn("connection", options=["Yg-Delta","Y-Delta","Yg-Yg","Y-Y","Delta-Delta","Delta-Yg","Y-Delta"])})
    except Exception:
        xfmrs_df = st.data_editor(st.session_state.xfmrs_df_9, num_rows="dynamic", use_container_width=True, key="xfmrs_editor_9")
    st.session_state.xfmrs_df_9 = xfmrs_df

    # -------------------- Sanitise numeric tables --------------------
    def sanitize_edges(df):
        cols = ["from","to","R1","X1","R2","X2","R0","X0"]
        for c in cols:
            if c in df.columns: df[c] = pd.to_numeric(df[c], errors="coerce")
        missing = df[df[["from","to"]].isna().any(axis=1)]
        if not missing.empty:
            st.warning("⚠️ Some lines missing 'from'/'to' — these rows ignored.")
        df = df.dropna(subset=["from","to"]).copy()
        df["from"] = df["from"].astype(int); df["to"] = df["to"].astype(int)
        for c in ["R1","X1","R2","X2","R0","X0"]:
            if c in df.columns: df[c] = df[c].fillna(1e6)
        return df

    def sanitize_xfmrs(df):
        cols = ["from","to","Z1_X","Z2_X","Z0_X","Zn1_R","Zn1_X","Zn2_R","Zn2_X"]
        for c in cols:
            if c in df.columns: df[c] = pd.to_numeric(df[c], errors="coerce")
        missing = df[df[["from","to"]].isna().any(axis=1)]
        if not missing.empty:
            st.warning("⚠️ Some xfmrs missing 'from'/'to' — these rows ignored.")
        df = df.dropna(subset=["from","to"]).copy()
        df["from"] = df["from"].astype(int); df["to"] = df["to"].astype(int)
        for c in ["Z1_X","Z2_X","Z0_X","Zn1_R","Zn1_X","Zn2_R","Zn2_X"]:
            if c in df.columns: df[c] = df[c].fillna(0.1)
        if "connection" not in df.columns: df["connection"] = "Yg-Delta"
        df["connection"] = df["connection"].fillna("Yg-Delta")
        return df

    try:
        clean_lines_df = sanitize_edges(lines_df)
    except Exception as e:
        st.error(f"Error processing lines: {e}")
        clean_lines_df = pd.DataFrame(default_lines)

    try:
        clean_xfmrs_df = sanitize_xfmrs(xfmrs_df)
    except Exception as e:
        st.error(f"Error processing transformers: {e}")
        clean_xfmrs_df = pd.DataFrame(default_xfmrs)

    # -------------------- Fault selection & phase mapping --------------------
    st.markdown("---")
    st.markdown("### 🔀 Fault selection")
    fault_bus = st.selectbox("Fault Bus", st.session_state.bus_data_9["Bus"].tolist(), index=2)
    fault_type = st.selectbox("Fault Type", ["LG","LL","LLG","LLL","LLLG"], index=0)

    if fault_type == "LG":
        phase = st.selectbox("Faulted phase", ["A","B","C"], index=0)
        pair = None
    elif fault_type in ("LL","LLG"):
        pair = st.selectbox("Faulted pair", ["B-C","C-A","A-B"], index=0)
        phase = None
    else:
        phase = "A"; pair = None

    ref_from = "A"
    if fault_type == "LG": ref_to = phase
    elif fault_type in ("LL","LLG"): ref_to = pair.split("-")[0]
    else: ref_to = "A"

    Rf = st.number_input("Fault R (pu)", value=0.0, step=0.01)
    Xf = st.number_input("Fault X (pu)", value=0.0, step=0.01)
    Zf = complex(Rf, Xf)

    # -------------------- Build graph and bus index --------------------
    buses = st.session_state.bus_data_9["Bus"].tolist()
    bus_idx = {b:i for i,b in enumerate(buses)}
    n = len(buses)

    G = nx.Graph()
    for b in buses:
        G.add_node(b)
    for r in clean_lines_df.to_dict(orient="records"):
        if int(r["from"]) in buses and int(r["to"]) in buses:
            G.add_edge(int(r["from"]), int(r["to"]), type="line")
    for r in clean_xfmrs_df.to_dict(orient="records"):
        if int(r["from"]) in buses and int(r["to"]) in buses:
            G.add_edge(int(r["from"]), int(r["to"]), type="xfmr")

    pos = default_pos if len(G.nodes)==9 else nx.spring_layout(G, seed=42)

    # -------------------- Build sequence Y-buses (Y1,Y2,Y0) --------------------
    Y1 = np.zeros((n,n), dtype=complex)
    Y2 = np.zeros((n,n), dtype=complex)
    Y0 = np.zeros((n,n), dtype=complex)

    def add_series(Y,i,j,Z):
        if abs(Z) < EPS or np.isinf(Z): return
        y = 1.0/Z
        Y[i,i] += y; Y[j,j] += y
        Y[i,j] -= y; Y[j,i] -= y

    def add_shunt(Y,i,Ysh):
        if abs(Ysh) > EPS: Y[i,i] += Ysh

    # lines -> per-sequence
    for r in clean_lines_df.to_dict(orient="records"):
        i = bus_idx.get(int(r["from"]))
        j = bus_idx.get(int(r["to"]))
        if i is None or j is None: continue
        Z1 = complex(r.get("R1",0.0), r.get("X1",0.0))
        Z2 = complex(r.get("R2",0.0), r.get("X2",0.0))
        Z0 = complex(r.get("R0",0.0), r.get("X0",0.0))
        add_series(Y1,i,j,Z1); add_series(Y2,i,j,Z2); add_series(Y0,i,j,Z0)

    # transformers (simplified rules)
    for r in clean_xfmrs_df.to_dict(orient="records"):
        i = bus_idx.get(int(r["from"]))
        j = bus_idx.get(int(r["to"]))
        if i is None or j is None: continue
        conn = str(r.get("connection","Yg-Delta")).lower().replace("–","-")
        Z1t = 1j * float(r.get("Z1_X",0.1)); Z2t = 1j * float(r.get("Z2_X",0.1)); Z0t = 1j * float(r.get("Z0_X",0.1))
        Zn1 = complex(float(r.get("Zn1_R",0.0)), float(r.get("Zn1_X",0.0)))
        Zn2 = complex(float(r.get("Zn2_R",0.0)), float(r.get("Zn2_X",0.0)))
        add_series(Y1,i,j,Z1t); add_series(Y2,i,j,Z2t)
        c = conn
        if c == "yg-yg":
            add_series(Y0,i,j,Z0t)
            add_shunt(Y0,i, invz(3*Zn1) if abs(Zn1)>EPS else 0+0j)
            add_shunt(Y0,j, invz(3*Zn2) if abs(Zn2)>EPS else 0+0j)
        elif "yg" in c and "delta" in c:
            if c.startswith("yg"):
                add_shunt(Y0,i, invz(Z0t + 3*Zn1) if abs(Z0t + 3*Zn1)>EPS else 0+0j)
            else:
                add_shunt(Y0,j, invz(Z0t + 3*Zn2) if abs(Z0t + 3*Zn2)>EPS else 0+0j)
        else:
            pass

    # small regularization
    def regularize(Y, name):
        isolated=[]
        for idx in range(Y.shape[0]):
            if np.allclose(Y[idx,:],0, atol=1e-16):
                isolated.append(idx); Y[idx,idx]+=1e-9
        if isolated: st.warning(f"⚠️ {name}: isolated bus idx {isolated} — added tiny shunt.")
        return Y

    Y1 = regularize(Y1,"Y1"); Y2 = regularize(Y2,"Y2"); Y0 = regularize(Y0,"Y0")

    # -------------------- Generators: convert table to sequence shunts & Norton inj --------------------
    gens = st.session_state.gens_df_9.to_dict(orient="records") if "gens_df_9" in st.session_state else []
    def_val_X1 = 0.20; def_val_X2 = 0.20; def_val_X0 = 0.05
    In1_total = 0+0j
    slack_bus = None
    for g in gens:
        try:
            bus = int(g.get("Bus"))
            if bus not in bus_idx: continue
            idx = bus_idx[bus]
            typ = str(g.get("Type","PV")).strip().lower()
            X1g = float(g.get("X1", def_val_X1)); X2g = float(g.get("X2", def_val_X2)); X0g = float(g.get("X0", def_val_X0))
            Rn = float(g.get("Rn",0.0)); Xn = float(g.get("Xn",0.0))
            Vmag = float(g.get("V_mag (pu)",1.0)); Vang = float(g.get("Angle (deg)",0.0))
            Eg = Vmag * np.exp(1j * np.deg2rad(Vang))
            Z1g = 1j * X1g; Z2g = 1j * X2g; Z0g = 1j * X0g + 3*complex(Rn,Xn)
            add_shunt(Y1, idx, invz(Z1g)); add_shunt(Y2, idx, invz(Z2g)); add_shunt(Y0, idx, invz(Z0g))
            if typ == "slack":
                slack_bus = bus
                if abs(Z1g)>EPS: In1_total += Eg * invz(Z1g)
        except Exception:
            continue

    if slack_bus is None:
        st.warning("⚠️ No Slack generator found in generator table — results may be invalid.")

    # -------------------- Prefault (+seq only) --------------------
    Iinj1_pf = np.zeros(n, dtype=complex)
    if slack_bus in bus_idx:
        Iinj1_pf[bus_idx[slack_bus]] += In1_total
    try:
        V1_pf = np.linalg.solve(Y1, Iinj1_pf)
    except np.linalg.LinAlgError:
        st.warning("⚠️ Y1 singular for prefault solve — using pseudo-inverse fallback for prefault voltages.")
        V1_pf = np.linalg.pinv(Y1) @ Iinj1_pf

    V1_th = V1_pf[bus_idx[fault_bus]]

    # Driving-point Thevenin impedances (safe inverse)
    Y1_inv = safe_inverse(Y1, name="Y1")
    Z1_th = Y1_inv[bus_idx[fault_bus], bus_idx[fault_bus]]
    Y2_inv = safe_inverse(Y2, name="Y2")
    Z2_th = Y2_inv[bus_idx[fault_bus], bus_idx[fault_bus]]
    Y0_inv = safe_inverse(Y0, name="Y0")
    Z0_th = Y0_inv[bus_idx[fault_bus], bus_idx[fault_bus]]

    # -------------------- Sequence fault currents --------------------
    def seq_currents(fault_type_sel, Zf_val):
        if fault_type_sel in ("LLL", "LLLG"):
            denom = Z1_th + Zf_val
            I1 = V1_th / denom
            return I1, 0+0j, 0+0j
        if fault_type_sel == "LG":
            denom = Z1_th + Z2_th + Z0_th + 3 * Zf_val
            I1 = V1_th / denom
            return I1, I1, I1
        if fault_type_sel == "LL":
            denom = Z1_th + Z2_th + Zf_val
            I1 = V1_th / denom
            return I1, -I1, 0+0j
        if fault_type_sel == "LLG":
            Aeq = Z2_th + Z0_th + 2 * Zf_val
            I1 = V1_th / (Z1_th + ((Z2_th + Zf_val) * (Z0_th + Zf_val)) / Aeq)
            I2 = -((Z0_th + Zf_val) / Aeq) * I1
            I0 = -((Z2_th + Zf_val) / Aeq) * I1
            return I1, I2, I0
        raise ValueError("Unknown fault type")

    I1f, I2f, I0f = seq_currents(fault_type, Zf)

    # -------------------- Solve sequence node voltages --------------------
    def solve_seq(Y, slack_inj=0+0j, fault_bus_sel=None, If_val=0+0j):
        Iinj = np.zeros(n, dtype=complex)
        if abs(slack_inj) > EPS and slack_bus in bus_idx:
            Iinj[bus_idx[slack_bus]] += slack_inj
        if fault_bus_sel is not None and abs(If_val) > EPS and fault_bus_sel in bus_idx:
            Iinj[bus_idx[fault_bus_sel]] += -If_val
        try:
            return np.linalg.solve(Y, Iinj)
        except np.linalg.LinAlgError:
            st.warning("⚠️ Direct solve failed (singular Y). Using pseudo-inverse fallback (pinv).")
            return np.linalg.pinv(Y) @ Iinj

    V1 = solve_seq(Y1, slack_inj=In1_total, fault_bus_sel=fault_bus, If_val=I1f)
    V2 = solve_seq(Y2, slack_inj=0, fault_bus_sel=fault_bus, If_val=I2f)
    V0 = solve_seq(Y0, slack_inj=0, fault_bus_sel=fault_bus, If_val=I0f)

    # -------------------- Phase voltages --------------------
    Va = V0 + V1 + V2
    Vb = V0 + a2 * V1 + a * V2
    Vc = V0 + a * V1 + a2 * V2
    Va, Vb, Vc = rotate_abc((Va, Vb, Vc), ref_from="A", ref_to=ref_to)

    # -------------------- Fault phase currents at faulted bus --------------------
    Ia_f = I0f + I1f + I2f
    Ib_f = I0f + a2 * I1f + a * I2f
    Ic_f = I0f + a * I1f + a2 * I2f
    Ia_f, Ib_f, Ic_f = rotate_abc((Ia_f, Ib_f, Ic_f), ref_from="A", ref_to=ref_to)

    if fault_type == "LG":
        If_mag_pu = abs({"A": Ia_f, "B": Ib_f, "C": Ic_f}[phase])
    elif fault_type == "LL":
        phase_map = {"B-C": (Ib_f, Ic_f), "C-A": (Ic_f, Ia_f), "A-B": (Ia_f, Ib_f)}
        p, q = phase_map[pair]
        If_mag_pu = abs(p - q)
    elif fault_type == "LLG":
        phase_map = {"B-C": (Ib_f, Ic_f), "C-A": (Ic_f, Ia_f), "A-B": (Ia_f, Ib_f)}
        p, q = phase_map[pair]
        If_mag_pu = abs(p + q)
    else:
        If_mag_pu = abs(Ia_f)

    If_A = If_mag_pu * Ibase_A
    SC_MVA = If_mag_pu * Sbase_MVA

    # -------------------- Bus voltages table --------------------
    Vph_base_kV = Vbase_kV / np.sqrt(3)
    bus_rows = []
    for b in buses:
        i = bus_idx[b]
        bus_rows.append({
            "Bus": b,
            "Va (pu)": phasor_str(Va[i]), "Vb (pu)": phasor_str(Vb[i]), "Vc (pu)": phasor_str(Vc[i]),
            "|Va| (pu)": abs(Va[i]), "|Vb| (pu)": abs(Vb[i]), "|Vc| (pu)": abs(Vc[i]),
            "Va (kV)": abs(Va[i]) * Vph_base_kV if show_units else None,
            "Vb (kV)": abs(Vb[i]) * Vph_base_kV if show_units else None,
            "Vc (kV)": abs(Vc[i]) * Vph_base_kV if show_units else None,
        })

    st.markdown("---")
    st.markdown("### 📉 Bus Voltages During Fault")
    st.dataframe(pd.DataFrame(bus_rows), use_container_width=True)

    # -------------------- Branch currents --------------------
    def seq_line_current(i, j, Z1, Z2, Z0):
        I1 = (V1[i] - V1[j]) / Z1 if abs(Z1) > EPS else 0+0j
        I2 = (V2[i] - V2[j]) / Z2 if abs(Z2) > EPS else 0+0j
        I0 = (V0[i] - V0[j]) / Z0 if abs(Z0) > EPS else 0+0j
        Ia = I0 + I1 + I2
        Ib = I0 + a2 * I1 + a * I2
        Ic = I0 + a * I1 + a2 * I2
        return rotate_abc((Ia, Ib, Ic), ref_from="A", ref_to=ref_to)

    line_rows = []
    for r in clean_lines_df.to_dict(orient="records"):
        i = bus_idx.get(int(r["from"])); j = bus_idx.get(int(r["to"]))
        if i is None or j is None: continue
        Z1 = complex(r["R1"], r["X1"]) if ("R1" in r and "X1" in r) else 1e9
        Z2 = complex(r["R2"], r["X2"]) if ("R2" in r and "X2" in r) else 1e9
        Z0 = complex(r["R0"], r["X0"]) if ("R0" in r and "X0" in r) else 1e9
        Ia, Ib, Ic = seq_line_current(i, j, Z1, Z2, Z0)
        line_rows.append({
            "Element": f"Line {int(r['from'])}-{int(r['to'])}",
            "Ia (pu)": phasor_str(Ia), "Ib (pu)": phasor_str(Ib), "Ic (pu)": phasor_str(Ic),
            "|Ia| (pu)": abs(Ia), "|Ib| (pu)": abs(Ib), "|Ic| (pu)": abs(Ic),
            "|Ia| (A)": abs(Ia) * Ibase_A if show_units else None,
            "|Ib| (A)": abs(Ib) * Ibase_A if show_units else None,
            "|Ic| (A)": abs(Ic) * Ibase_A if show_units else None,
        })

    # transformers branch currents
    for r in clean_xfmrs_df.to_dict(orient="records"):
        i = bus_idx.get(int(r["from"])); j = bus_idx.get(int(r["to"]))
        if i is None or j is None: continue
        conn = str(r.get("connection","Yg-Delta")).lower().replace("–","-")
        Z1t = 1j * float(r.get("Z1_X",0.1)); Z2t = 1j * float(r.get("Z2_X",0.1))
        if conn in ("yg-yg","y-yg","yg-y"):
            Z0t = 1j * float(r.get("Z0_X",0.1)); I0 = (V0[i] - V0[j]) / Z0t if abs(Z0t) > EPS else 0+0j
        else: I0 = 0+0j
        I1 = (V1[i] - V1[j]) / Z1t if abs(Z1t) > EPS else 0+0j
        I2 = (V2[i] - V2[j]) / Z2t if abs(Z2t) > EPS else 0+0j
        Ia = I0 + I1 + I2; Ib = I0 + a2 * I1 + a * I2; Ic = I0 + a * I1 + a2 * I2
        Ia, Ib, Ic = rotate_abc((Ia, Ib, Ic), ref_from="A", ref_to=ref_to)
        line_rows.append({
            "Element": f"Xfmr {int(r['from'])}-{int(r['to'])} ({r.get('connection','?')})",
            "Ia (pu)": phasor_str(Ia), "Ib (pu)": phasor_str(Ib), "Ic (pu)": phasor_str(Ic),
            "|Ia| (pu)": abs(Ia), "|Ib| (pu)": abs(Ib), "|Ic| (pu)": abs(Ic),
            "|Ia| (A)": abs(Ia) * Ibase_A if show_units else None,
            "|Ib| (A)": abs(Ib) * Ibase_A if show_units else None,
            "|Ic| (A)": abs(Ic) * Ibase_A if show_units else None,
        })

    st.markdown("---")
    st.markdown("### ⚡ Branch Phase Currents during Fault (Lines & Transformers)")
    st.dataframe(pd.DataFrame(line_rows), use_container_width=True)

    # -------------------- Fault result summary --------------------
    st.markdown("---")
    st.markdown("### 📌 Fault Summary")
    summary = {
        "Fault Bus": fault_bus,
        "Fault Type": fault_type,
        "Fault (pu)": f"{Zf.real:.3f} + j{Zf.imag:.3f}",
        "If (pu)": round(float(If_mag_pu),6),
        "If (A)": round(float(If_A),2),
        "SC MVA": round(float(SC_MVA),3)
    }
    st.table(pd.DataFrame([summary]).T)

    # -------------------- Network Diagram --------------------
    st.markdown("---")
    st.markdown("### 🗺 Network Diagram (bus colors: orange=Slack, green=PV, blue=PQ, red=faulted)")

    node_colors = []
    for b in buses:
        typ = st.session_state.bus_data_9.loc[st.session_state.bus_data_9["Bus"]==b,"Type"].values[0]
        if b == fault_bus:
            node_colors.append("red")
        elif typ == "Slack":
            node_colors.append("orange")
        elif typ == "PV":
            node_colors.append("lightgreen")
        else:
            node_colors.append("skyblue")

    fig, ax = plt.subplots(figsize=(8,6))
    nx.draw(G, pos, with_labels=True, node_size=1200, node_color=node_colors, font_weight="bold", ax=ax)
    st.pyplot(fig)
# ================== PROTECTION SCHEME — TAB 2 ==================
    st.subheader("🛡 Protection Scheme for 9-Bus System")

    # Select bus for protection study
    prot_bus = st.selectbox("Select Bus for Relay Study", list(range(1, 10)), index=4)

    st.markdown("#### ⚙️ Relay & Protection Parameters")
    colA, colB, colC = st.columns(3)
    with colA:
        prot_curve2 = st.selectbox(
            "Relay Curve Type",
            ["IEC Normal Inverse", "IEC Very Inverse", "IEC Extremely Inverse", "Definite Time"],
            index=0,
            key="prot_curve2"
        )
    with colB:
        Ip_primary2 = st.number_input("Primary Pickup (A)", min_value=0.1, value=80.0, step=1.0)
        TMS_primary2 = st.number_input("Primary TMS", min_value=0.01, value=0.1, step=0.01)
    with colC:
        Ip_backup2 = st.number_input("Backup Pickup (A)", min_value=0.1, value=100.0, step=1.0)
        TMS_backup2 = st.number_input("Backup TMS", min_value=0.01, value=0.2, step=0.01)

    colD, colE = st.columns(2)
    with colD:
        coord_margin2 = st.number_input("Coordination Margin Δt (s)", 0.0, 1.0, 0.2, 0.01)
    with colE:
        cb_time2 = st.number_input("Circuit Breaker Clearing Time (s)", 0.0, 1.0, 0.05, 0.01)

    primary_fail2 = st.checkbox("Simulate Primary Failure?", False)

    # ---- Trip time function ----
    def calc_trip(I, Ip, curve, TMS, def_t=None):
        M = I / max(Ip, 1e-9)
        if M <= 1:
            return None
        if curve == "IEC Normal Inverse":
            t = TMS * (0.14 / (pow(M, 0.02) - 1))
        elif curve == "IEC Very Inverse":
            t = TMS * (13.5 / (M - 1))
        elif curve == "IEC Extremely Inverse":
            t = TMS * (80 / (pow(M, 2) - 1))
        else:
            t = float(def_t if def_t is not None else 0.3)
        return max(t, 0)

    st.markdown("#### ⚡ Fault Details")
    IfA2 = st.number_input("Enter Fault Current at Bus (A)", min_value=0.0, value=500.0, step=10.0)

    t1 = calc_trip(IfA2, Ip_primary2, prot_curve2, TMS_primary2)
    t2 = calc_trip(IfA2, Ip_backup2, prot_curve2, TMS_backup2)

    if t1 and t2:
        t2 = max(t2, t1 + coord_margin2)

    if (t1 is None) and (t2 is None):
        st.error("⚠️ No relay operates (current below pickup).")
    else:
        who = "Primary" if (t1 and not primary_fail2) else "Backup"
        t_clear2 = (t1 if who == "Primary" else t2) + cb_time2
        st.success(f"✅ Fault cleared by **{who} Relay** in {t_clear2:.3f} s")

        # --- Chart ---
        fig_prot2 = go.Figure()
        if t1:
            fig_prot2.add_trace(go.Bar(
                x=[t1], y=["Primary"], orientation="h",
                marker=dict(color="#FF4C4C"), text=[f"{t1:.3f}s"]
            ))
        if t2:
            fig_prot2.add_trace(go.Bar(
                x=[t2], y=["Backup"], orientation="h",
                marker=dict(color="#FFA500"), text=[f"{t2:.3f}s"]
            ))
        fig_prot2.update_layout(
            title=f"Relay Coordination — Bus {prot_bus}",
            xaxis_title="Time (s)",
            template="plotly_dark",
            height=350
        )
        if t_clear2:
            fig_prot2.add_vline(
                x=t_clear2, line_dash="dash",
                annotation_text=f"Cleared @ {t_clear2:.3f}s", annotation_position="top right"
            )
        st.plotly_chart(fig_prot2, use_container_width=True)

        # --- Log Table ---
        st.markdown("#### 📋 Operation Log")
        log_df2 = pd.DataFrame([{
            "Bus": prot_bus,
            "If (A)": round(IfA2, 2),
            "Primary M (I/Ip)": round(IfA2 / Ip_primary2, 2),
            "Backup M (I/Ip)": round(IfA2 / Ip_backup2, 2),
            "Primary Trip (s)": None if t1 is None else round(t1, 4),
            "Backup Trip (s)": None if t2 is None else round(t2, 4),
            "Cleared By": who,
            "Cleared @ (s)": round(t_clear2, 4)
        }])
        st.dataframe(log_df2, use_container_width=True)
    with st.expander("ℹ️ Notes (modeling)"):
        st.write("""
- This is an educational symmetrical-components model for a 9-bus system.
- Transformer zero-sequence handling is simplified (academic approximation).
- For production-grade fault studies use dedicated tools (ETAP, PSCAD, PSS/E, DIgSILENT) with detailed machine & transformer models.
- Ensure exactly one Slack generator selected in the generator table; PV buses should be listed as PV in Bus Manager if they have generators.
""")

# -------------------- END TAB2 (MULTI-FAULT) --------------------
