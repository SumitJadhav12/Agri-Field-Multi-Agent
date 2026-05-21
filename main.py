from graph import build_agri_graph
from datetime import datetime
import os
import webbrowser
from memory import store_farm_data

def run_agri_research(crop: str, location: str):
    print("="*100)
    print("🌾 Autonomous Agricultural Field Monitoring Agent")
    print(f"Crop     : {crop}")
    print(f"Location : {location}")
    print("="*100 + "\n")
    
    graph = build_agri_graph()
    result = graph.invoke({"crop": crop, "location": location})
    
    print("\n" + "="*100)
    print(result.get("final_report"))
    print("="*100)
    
    # Save Report
    os.makedirs("reports", exist_ok=True)
    filename = f"reports/Agri_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(result.get("final_report"))
    
    print(f"💾 Report saved: {filename}")
    
    # Store in FAISS Vector DB
    store_farm_data(location, result.get("final_report"))
    
    # Auto open report
    try:
        webbrowser.open(f"file://{os.path.abspath(filename)}")
        print("🚀 Report opened in browser")
    except:
        pass


if __name__ == "__main__":
    print("=== Agricultural Field Agent - Console Mode ===\n")
    
    crop = input("Enter Crop Type (e.g., Soybean, Cotton, Wheat): ").strip()
    location = input("Enter Field Location (e.g., Maharashtra, Pune): ").strip()
    
    if crop and location:
        run_agri_research(crop, location)
    else:
        print("❌ Please enter both crop and location.")