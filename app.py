import streamlit as st
import os
from datetime import datetime
from graph import build_agri_graph
from memory import store_farm_data

st.set_page_config(page_title="Agri Field Agent", layout="wide")
st.title("🌾 Autonomous Agricultural Field Agent")
st.caption("Satellite + Drone Powered Intelligent Crop Monitoring System")

# Expanded Crop List
crops = [
    "Soybean", "Cotton", "Wheat", "Rice", "Sugarcane", 
    "Maize", "Tomato", "Onion", "Potato", "Grapes", 
    "Pomegranate", "Mango", "Banana", "Chickpea", "Groundnut",
    "Sunflower", "Mustard", "Turmeric", "Chilli", "Brinjal",
    "Okra", "Cabbage", "Cauliflower", "Garlic", "Ginger"
]

col1, col2 = st.columns(2)

with col1:
    crop = st.selectbox("Select Crop", crops, index=0)

with col2:
    location = st.text_input("Field Location", 
                            placeholder="e.g., Maharashtra, Pune",
                            value="Maharashtra, Pune")

if st.button("🚀 Start Field Monitoring & Analysis", type="primary", use_container_width=True):
    with st.spinner(f"Analyzing {crop} field conditions using AI agents..."):
        try:
            graph = build_agri_graph()
            result = graph.invoke({"crop": crop, "location": location})
            
            st.success("✅ Analysis Completed Successfully!")
            
            st.subheader(f"📊 Monitoring Report: {crop} in {location}")
            st.markdown(result["final_report"])
            
            # Save Report
            os.makedirs("reports", exist_ok=True)
            filename = f"reports/Agri_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(result["final_report"])
            
            store_farm_data(location, result["final_report"])
            
            # Download Button
            st.download_button(
                label="📥 Download Full Report (Markdown)",
                data=result["final_report"],
                file_name=filename,
                mime="text/markdown"
            )
            
        except Exception as e:
            st.error(f"Error during analysis: {e}")

# Footer
st.info("💡 Tip: Try different crops and locations to see how the agent adapts its recommendations.")
st.caption("Multi-Agent System | Powered by Groq + FAISS + LangGraph")