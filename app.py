import streamlit as st
import requests
import pandas as pd

# Page Config
st.set_page_config(page_title="Weather Time-Series Analytics", page_icon="📈")

def get_weather_analytics(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    # KEY CHANGE: We are requesting 'hourly' data for 'temperature_2m'
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m",
        "timezone": "auto"
    }
    
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    return None

# --- UI Layout ---
st.title("📈 Weather Time-Series Analytics")
st.markdown("Ingesting and visualizing 7-day temperature trends via REST API.")

# Sidebar for Inputs
with st.sidebar:
    st.header("Parameters")
    city = st.text_input("City", "Adama")
    # Using Adama's coords as default
    lat = st.number_input("Latitude", value=8.54)
    lon = st.number_input("Longitude", value=39.27)
    analyze_btn = st.button("Generate Analytics")

if analyze_btn:
    data = get_weather_analytics(lat, lon)
    
    if data:
        # 1. Extract the Time-Series Lists
        times = data['hourly']['time']
        temps = data['hourly']['temperature_2m']
        
        # 2. Data Engineering: Convert to a Pandas DataFrame
        # This makes it easy to plot and analyze
        df = pd.DataFrame({
            "Time": pd.to_datetime(times),
            "Temp_Celsius": temps
        })
        
        # 3. Visual Presentation
        st.subheader(f"7-Day Forecast for {city}")
        
        # Metrics for high/low (Analytical insights)
        col1, col2, col3 = st.columns(3)
        col1.metric("Max Temp", f"{max(temps)}°C")
        col2.metric("Min Temp", f"{min(temps)}°C")
        col3.metric("Avg Temp", f"{round(sum(temps)/len(temps), 1)}°C")

        # The Time-Series Chart
        st.line_chart(df.set_index("Time"))
        
        # Show the raw data table (Data Engineers always check the raw source!)
        with st.expander("View Raw JSON Ingestion Table"):
            st.write(df)
            
        st.success("✅ Time-series data ingested and processed.")
    else:
        st.error("Failed to connect to the Weather API.")