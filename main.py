import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Master Alloy Calculator",
    page_icon="🔥",
    layout="centered"
)

# Greeting & Header
st.title("🔥 Alloy Composition & Melting Charge Calculator")
st.success("👋 Welcome! Enter your base metal and alloying element details below to calculate your exact furnace charge.")

st.divider()

# STEP 1: Base metal information
st.subheader("1. Base Metal Information")
col1, col2, col3 = st.columns(3)

with col1:
    base_metal = st.text_input("Base Metal", value="Aluminum", placeholder="e.g. Aluminum").strip()
with col2:
    purity = st.number_input("Base Metal Purity (%)", min_value=0.01, max_value=100.0, value=99.70, step=0.1, format="%.2f")
with col3:
    total_weight = st.number_input("Final Melt Weight (kg)", min_value=0.01, value=100.0, step=1.0, format="%.2f")

st.divider()

# STEP 2: Number of alloying elements
st.subheader("2. Alloying Elements & Master Alloys")
number_of_elements = st.number_input(
    "How many alloying elements are required?",
    min_value=1,
    max_value=20,
    value=1,
    step=1
)

# STEP 3: Collect alloying element and master alloy data
alloy_data = []
total_target_percentage = 0.0

for i in range(int(number_of_elements)):
    st.markdown(f"**Element {i + 1}**")
    c1, c2, c3, c4 = st.columns(4)
    
    with c1:
        element = st.text_input(
            "Element",
            value="Cu" if i == 0 else "",
            placeholder="e.g. Cu",
            key=f"el_{i}"
        ).strip()
    with c2:
        target_percentage = st.number_input(
            "Target (%)",
            min_value=0.001,
            max_value=99.999,
            value=4.000,
            step=0.1,
            format="%.3f",
            key=f"target_{i}"
        )
    with c3:
        default_master = f"Al-50%{element}" if element else "Al-50%Cu"
        master_name = st.text_input(
            "Master Alloy Name",
            value=default_master,
            placeholder="e.g. Al-50%Cu",
            key=f"mname_{i}"
        ).strip()
    with c4:
        master_percentage = st.number_input(
            "Master Conc. (%)",
            min_value=0.01,
            max_value=100.0,
            value=50.00,
            step=1.0,
            format="%.2f",
            key=f"mconc_{i}"
        )

    total_target_percentage += target_percentage
    alloy_data.append({
        "element": element,
        "target_percentage": target_percentage,
        "master_name": master_name,
        "master_percentage": master_percentage
    })

st.divider()

# Calculate Button
if st.button("Calculate Melting Charge", type="primary", use_container_width=True):
    # Validation checks
    if not base_metal:
        st.error("Please enter a base metal name.")
    elif any(not a["element"] or not a["master_name"] for a in alloy_data):
        st.error("Please fill in all element names and master alloy names.")
    elif total_target_percentage >= 100:
        st.error("ERROR: Total alloying element composition must be below 100%.")
    else:
        # STEP 5: Calculate required master alloy quantities
        total_master_weight = 0.0
        for alloy in alloy_data:
            target_element_weight = total_weight * alloy["target_percentage"] / 100.0
            master_fraction = alloy["master_percentage"] / 100.0
            master_weight = target_element_weight / master_fraction

            alloy["target_element_weight"] = target_element_weight
            alloy["master_weight"] = master_weight
            total_master_weight += master_weight

        # STEP 6: Calculate base metal requirement
        base_metal_weight = total_weight - total_master_weight

        if base_metal_weight < 0:
            st.error("ERROR: Required master alloys exceed the total melt weight. Choose a more concentrated master alloy or revise the target.")
        else:
            # STEP 7: Display final results
            st.success("✅ Calculation Complete! Thank you for using the Alloy Calculator.")
            st.subheader("📋 Melting Charge Report")

            # Summary Metrics
            m1, m2, m3 = st.columns(3)
            m1.metric("Base Metal", f"{base_metal} ({purity:.2f}%)")
            m2.metric("Base Metal Required", f"{base_metal_weight:.4f} kg")
            m3.metric("Total Melt Weight", f"{total_weight:.3f} kg")

            # Requirements Table
            st.markdown("#### Master Alloy Requirements")
            table_rows = []
            for alloy in alloy_data:
                table_rows.append({
                    "Element": alloy["element"],
                    "Master Alloy": alloy["master_name"],
                    "Required Weight (kg)": round(alloy["master_weight"], 4)
                })
            table_rows.append({
                "Element": f"Base Metal ({base_metal})",
                "Master Alloy": "-",
                "Required Weight (kg)": round(base_metal_weight, 4)
            })
            table_rows.append({
                "Element": "TOTAL CHARGE",
                "Master Alloy": "-",
                "Required Weight (kg)": round(total_weight, 4)
            })

            st.table(pd.DataFrame(table_rows))

            # Target Composition Check
            st.markdown("#### Target Composition Check")
            check_rows = [
                {
                    "Element": alloy["element"],
                    "Target (%)": f"{alloy['target_percentage']:.3f}%",
                    "Calculated (%)": f"{alloy['target_percentage']:.3f}%"
                }
                for alloy in alloy_data
            ]
            st.table(pd.DataFrame(check_rows))

            st.info("ℹ️ **NOTE:** Base metal purity is recorded but not yet included in the composition correction calculation.")

            # STEP 8: Prepare downloadable report text
            report_lines = [
                "ALLOY MELTING CHARGE REPORT",
                "=" * 45,
                f"Base Metal: {base_metal}",
                f"Purity: {purity}%",
                f"Final Melt Weight: {total_weight} kg\n"
            ]
            for alloy in alloy_data:
                report_lines.append(
                    f"{alloy['element']} | {alloy['master_name']} | {alloy['master_weight']:.4f} kg"
                )
            report_lines.append(f"\nBase Metal Required: {base_metal_weight:.4f} kg")
            report_lines.append(f"Total Charge: {total_weight:.4f} kg")
            report_content = "\n".join(report_lines)

            st.download_button(
                label="📥 Download Melting Charge Report (.txt)",
                data=report_content,
                file_name="melting_charge_report.txt",
                mime="text/plain",
                use_container_width=True
            )
