import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="AI LCA Tool", layout="wide")

# -------------------------------
# Login System
# -------------------------------
def login():
    st.title("🔐 LCA Dashboard Login")

    username = st.text_input("👤 Username")
    password = st.text_input("🔑 Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1417":
            st.session_state["logged_in"] = True
            st.success("✅ Login successful! Welcome Admin.")
        else:
            st.error("❌ Invalid username or password")

# -------------------------------
# Dashboard
# -------------------------------
def dashboard():
    st.title("🌍 Life Cycle Assessment (LCA) Dashboard")

    # Logout
    if st.button("🚪 Logout"):
        st.session_state["logged_in"] = False
        st.rerun()

    # File upload
    uploaded_file = st.file_uploader("📂 Upload your dataset (CSV or Excel)", type=["csv", "xlsx"])

    if uploaded_file:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.subheader("📊 Uploaded Dataset")
        st.dataframe(df.head())

        # ✅ Calculations
        results = {
            "CO2 Emissions (kg)": df["CO2_Emissions_kg"].sum(),
            "SOx Emissions (kg)": df["SOx_Emissions_kg"].sum(),
            "NOx Emissions (kg)": df["NOx_Emissions_kg"].sum(),
            "Energy Consumption (kWh)": df["Energy_Consumption_kWh"].sum(),
            "Water Consumption (Liters)": df["Water_Consumption_Liters"].sum(),
            "Waste Slag (tons)": df["Waste_Slag_Quantity"].sum(),
            "Avg Scrap Content (%)": df["Scrap_Content_Percentage"].mean(),
            "Avg Recycling Rate (%)": df["Recycling_Rate_Percentage"].mean(),
            "Avg Ore Grade": df["Ore_Grade"].mean()
        }

        # ✅ Overall LCA Score (weighted formula example)
        score = (
            (results["Avg Recycling Rate (%)"] * 0.3) +
            (results["Avg Scrap Content (%)"] * 0.2) +
            (results["Avg Ore Grade"] * 5)  # scaled factor
            - (results["CO2 Emissions (kg)"] / 1e6) * 0.1
            - (results["Energy Consumption (kWh)"] / 1e6) * 0.1
        )
        score = max(0, round(score, 2))  # keep score positive

        # ✅ Results display
        st.subheader("📌 LCA Results")
        col1, col2, col3 = st.columns(3)
        col1.metric("CO2 Emissions", f"{results['CO2 Emissions (kg)']:.2f} kg")
        col2.metric("SOx Emissions", f"{results['SOx Emissions (kg)']:.2f} kg")
        col3.metric("NOx Emissions", f"{results['NOx Emissions (kg)']:.2f} kg")

        col4, col5, col6 = st.columns(3)
        col4.metric("Energy Consumption", f"{results['Energy Consumption (kWh)']:.2f} kWh")
        col5.metric("Water Consumption", f"{results['Water Consumption (Liters)']:.2f} L")
        col6.metric("Waste Slag", f"{results['Waste Slag (tons)']:.2f} tons")

        col7, col8, col9 = st.columns(3)
        col7.metric("Avg Scrap Content", f"{results['Avg Scrap Content (%)']:.2f} %")
        col8.metric("Avg Recycling Rate", f"{results['Avg Recycling Rate (%)']:.2f} %")
        col9.metric("Avg Ore Grade", f"{results['Avg Ore Grade']:.2f}")

        # ✅ Overall LCA Score
        st.subheader("🌟 Overall LCA Score")
        st.metric("LCA Sustainability Score", f"{score}/100")

        # ✅ Short Summary
        st.info(
            f"Summary: The system emitted **{results['CO2 Emissions (kg)']:.0f} kg CO2**, "
            f"consumed **{results['Energy Consumption (kWh)']:.0f} kWh energy** and "
            f"**{results['Water Consumption (Liters)']:.0f} L water**, "
            f"while maintaining an average recycling rate of "
            f"**{results['Avg Recycling Rate (%)']:.2f}%**."
        )

        # -------------------
        # Visualizations (smaller + side by side)
        # -------------------
        st.subheader("📈 Visualizations")
        colA, colB, colC = st.columns(3)

        # Emissions comparison
        with colA:
            fig, ax = plt.subplots(figsize=(3.5,3))
            ax.bar(["CO2", "SOx", "NOx"], [
                results['CO2 Emissions (kg)'],
                results['SOx Emissions (kg)'],
                results['NOx Emissions (kg)']
            ], color=["#FF6B6B", "#4ECDC4", "#45B7D1"])
            ax.set_ylabel("kg", fontsize=8)
            ax.set_title("Emissions", fontsize=10)
            st.pyplot(fig)

        # Resource use
        with colB:
            fig, ax = plt.subplots(figsize=(3.5,3))
            ax.bar(["Energy", "Water", "Slag"], [
                results["Energy Consumption (kWh)"],
                results["Water Consumption (Liters)"],
                results["Waste Slag (tons)"]
            ], color=["#FFA726", "#29B6F6", "#8D6E63"])
            ax.set_title("Resources", fontsize=10)
            st.pyplot(fig)

        # Scrap & Recycling pie chart
        with colC:
            fig, ax = plt.subplots(figsize=(3.5,3))
            ax.pie(
                [results["Avg Scrap Content (%)"], results["Avg Recycling Rate (%)"],
                 max(0, 100 - (results["Avg Scrap Content (%)"] + results["Avg Recycling Rate (%)"]))],
                labels=["Scrap", "Recycle", "Other"],
                autopct='%1.1f%%',
                colors=["#66BB6A", "#42A5F5", "#BDBDBD"],
                textprops={"fontsize": 8}
            )
            ax.set_title("Material Efficiency", fontsize=10)
            st.pyplot(fig)

    else:
        st.info("👆 Upload a CSV/Excel file to begin analysis.")

# -------------------------------
# Main
# -------------------------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    login()
else:
    dashboard()
