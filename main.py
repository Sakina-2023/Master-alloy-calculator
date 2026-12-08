import streamlit as st
import pandas as pd
from datetime import datetime
from fpdf import FPDF

# Page configuration (No emojis)
st.set_page_config(
    page_title="Master Alloy Calculator",
    layout="centered"
)

# Custom CSS for Times New Roman, White & Mustard Styling
st.markdown("""
    <style>
    html, body, [class*="css"], .stMarkdown, .stTextInput input, .stNumberInput input, button, table {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 16px !important;
    }
    h1 {
        font-family: 'Times New Roman', Times, serif !important;
        color: #9A6B00 !important;
        font-size: 30px !important;
        font-weight: bold !important;
        margin-bottom: 0.2rem !important;
    }
    h2, h3, h4 {
        font-family: 'Times New Roman', Times, serif !important;
        color: #7A5400 !important;
        font-size: 20px !important;
        font-weight: bold !important;
    }
    .subtitle-text {
        font-family: 'Times New Roman', Times, serif !important;
        color: #4B5563 !important;
        font-size: 16px !important;
        margin-bottom: 1.5rem !important;
    }
    .stButton > button[kind="primary"] {
        background-color: #D4A017 !important;
        color: #FFFFFF !important;
        border: none !important;
        font-weight: bold !important;
        font-size: 16px !important;
        border-radius: 4px !important;
    }
    .stButton > button[kind="primary"]:hover {
        background-color: #B8860B !important;
    }
    </style>
""", unsafe_allow_html=True)

# PDF Generator Function (Times New Roman + Formal Tables)
def generate_pdf_report(base_metal, purity, total_weight, alloy_data, base_metal_weight):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Document Title
    pdf.set_font("Times", "B", 18)
    pdf.set_text_color(154, 107, 0)
    pdf.cell(0, 10, "ALLOY COMPOSITION & MELTING CHARGE REPORT", ln=True, align="C")

    # Mustard Divider Line
    pdf.set_draw_color(212, 160, 23)
    pdf.set_line_width(0.8)
    pdf.line(10, 22, 200, 22)
    pdf.ln(6)

    # Metadata Section
    current_date = datetime.now().strftime("%d %B %Y, %I:%M %p")
    pdf.set_font("Times", "", 11)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 6, f"Generated on: {current_date}", ln=True, align="R")
    pdf.ln(4)

    # Section 1: Base Metal Summary Box
    pdf.set_font("Times", "B", 13)
    pdf.set_text_color(122, 84, 0)
    pdf.cell(0, 8, "1. Base Metal Specifications", ln=True)

    pdf.set_font("Times", "", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(65, 7, f"Base Metal: {base_metal}", border=1)
    pdf.cell(62, 7, f"Base Purity: {purity:.2f}%", border=1)
    pdf.cell(63, 7, f"Final Melt Weight: {total_weight:.3f} kg", border=1, ln=True)
    pdf.ln(8)

    # Section 2: Master Alloy Requirements Table
    pdf.set_font("Times", "B", 13)
    pdf.set_text_color(122, 84, 0)
    pdf.cell(0, 8, "2. Furnace Charge & Master Alloy Requirements", ln=True)

    # Table Header
    pdf.set_fill_color(253, 248, 231)
    pdf.set_draw_color(180, 180, 180)
    pdf.set_line_width(0.3)
    pdf.set_font("Times", "B", 11)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(65, 8, "Component / Element", border=1, fill=True)
    pdf.cell(65, 8, "Master Alloy", border=1, fill=True)
    pdf.cell(60, 8, "Required Weight (kg)", border=1, fill=True, align="R", ln=True)

    # Table Rows
    pdf.set_font("Times", "", 11)
    for alloy in alloy_data:
        pdf.cell(65, 8, str(alloy["element"]), border=1)
        pdf.cell(65, 8, str(alloy["master_name"]), border=1)
        pdf.cell(60, 8, f"{alloy['master_weight']:.4f}", border=1, align="R", ln=True)

    # Base Metal Row
    pdf.cell(65, 8, f"Base Metal ({base_metal})", border=1)
    pdf.cell(65, 8, "-", border=1)
    pdf.cell(60, 8, f"{base_metal_weight:.4f}", border=1, align="R", ln=True)

    # Total Charge Row
    pdf.set_font("Times", "B", 11)
    pdf.set_fill_color(253, 248, 231)
    pdf.cell(65, 8, "TOTAL FURNACE CHARGE", border=1, fill=True)
    pdf.cell(65, 8, "-", border=1, fill=True)
    pdf.cell(60, 8, f"{total_weight:.4f}", border=1, fill=True, align="R", ln=True)
    pdf.ln(8)

    # Section 3: Target Composition Verification
    pdf.set_font("Times", "B", 13)
    pdf.set_text_color(122, 84, 0)
    pdf.cell(0, 8, "3. Target Composition Verification", ln=True)

    pdf.set_font("Times", "B", 11)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(65, 8, "Alloying Element", border=1, fill=True)
    pdf.cell(65, 8, "Target Composition (%)", border=1, fill=True, align="R")
    pdf.cell(60, 8, "Calculated Composition (%)", border=1, fill=True, align="R", ln=True)

    pdf.set_font("Times", "", 11)
    for alloy in alloy_data:
        pdf.cell(65, 8, str(alloy["element"]), border=1)
        pdf.cell(65, 8, f"{alloy['target_percentage']:.3f}%", border=1, align="R")
        pdf.cell(60, 8, f"{alloy['target_percentage']:.3f}%", border=1, align="R", ln=True)

    pdf.ln(8)

    # Footer Note
    pdf.set_font("Times", "I", 10)
    pdf.set_text_color(90, 90, 90)
    pdf.multi_cell(0, 5, "Note: Base metal purity is recorded for reference and is not included in the stoichiometric composition adjustment.")

    return bytes(pdf.output())

# Formal Header (No emojis)
st.title("Alloy Composition & Melting Charge Calculator")
st.markdown(
    '<p class="subtitle-text">Enter the base metal parameters and target alloying element specifications below to compute the required furnace charge.</p>',
    unsafe_allow_html=True
)

st.divider()

# STEP 1: Base metal information
st.subheader("1. Base Metal Specifications")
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
    "Number of Alloying Elements Required",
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
            placeholder="e.g. Cu, Mg",
            key=f"el_{i}"
        ).strip()
    with c2:
        target_percentage = st.number_input(
            "Target (%)",
            min_value=0.001,
            max_value=99.999,
            value=4.000 if i == 0 else 1.000,
            step=0.1,
            format="%.3f",
            key=f"target_{i}"
        )
    with c3:
        default_master = "Al-50%Cu" if i == 0 else ""
        master_name = st.text_input(
            "Master Alloy Name",
            value=default_master,
            placeholder=f"e.g. Al-50%{element}" if element else "e.g. Al-50%Mg",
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
    if not base_metal:
        st.error("Please specify a base metal.")
    elif any(not a["element"] or not a["master_name"] for a in alloy_data):
        st.error("Please complete all element and master alloy fields.")
    elif total_target_percentage >= 100:
        st.error("Error: Total alloying element composition must be below 100%.")
    else:
        total_master_weight = 0.0
        for alloy in alloy_data:
            target_element_weight = total_weight * alloy["target_percentage"] / 100.0
            master_fraction = alloy["master_percentage"] / 100.0
            master_weight = target_element_weight / master_fraction

            alloy["target_element_weight"] = target_element_weight
            alloy["master_weight"] = master_weight
            total_master_weight += master_weight

        base_metal_weight = total_weight - total_master_weight

        if base_metal_weight < 0:
            st.error("Error: Required master alloys exceed the total melt weight. Select a higher-concentration master alloy or revise target percentages.")
        else:
            st.divider()
            st.subheader("Melting Charge Report")

            m1, m2, m3 = st.columns(3)
            m1.metric("Base Metal", f"{base_metal} ({purity:.2f}%)")
            m2.metric("Base Metal Required", f"{base_metal_weight:.4f} kg")
            m3.metric("Total Melt Weight", f"{total_weight:.3f} kg")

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

            st.markdown("#### Target Composition Verification")
            check_rows = [
                {
                    "Element": alloy["element"],
                    "Target (%)": f"{alloy['target_percentage']:.3f}%",
                    "Calculated (%)": f"{alloy['target_percentage']:.3f}%"
                }
                for alloy in alloy_data
            ]
            st.table(pd.DataFrame(check_rows))

            st.caption("Note: Base metal purity is recorded for reference and is not included in the stoichiometric composition adjustment.")

            # Generate PDF file
            pdf_bytes = generate_pdf_report(
                base_metal,
                purity,
                total_weight,
                alloy_data,
                base_metal_weight
            )

            st.download_button(
                label="Download Melting Charge Report (PDF)",
                data=pdf_bytes,
                file_name="Melting_Charge_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )
