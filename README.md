# Weather Time-Series Analytics 📈

A professional Data Engineering and Analytics dashboard that ingests, processes, and visualizes 7-day hourly weather trends. This project demonstrates how to handle **complex JSON arrays**, transform data using **Pandas**, and build an interactive UI for technical insights.

## 🚀 Key Analytical Features
- **Array Processing**: Ingests and maps 168+ hourly data points (24h × 7d) from a REST API.
- **Data Transformation**: Uses **Pandas DataFrames** to structure raw JSON into a time-indexed format.
- **Statistical Metrics**: Automatically calculates **Max, Min, and Average** temperatures for the selected period.
- **Dynamic Visualization**: Renders interactive line charts to reveal daily temperature "wave" patterns.

## 🛠️ Tech Stack
- **Backend**: Python 3.x
- **Data Ingestion**: `requests` (REST API Architecture)
- **Data Processing**: `pandas` (Industry-standard data manipulation)
- **Frontend/UI**: `streamlit` (Web-based analytical dashboard)

## 📖 Data Engineering Principles
Following the "Introduction to APIs in Python" roadmap, this project implements:
1. **API Chaining**: Preparing for multi-source data ingestion.
2. **JSON Nested Access**: Navigating deep JSON structures to extract hourly lists.
3. **Time-Series Mapping**: Synchronizing UTC timestamps with local temperature readings.
4. **Status-Line Validation**: Ensuring 200 OK before executing heavy data transformations.



## 📋 Installation & Usage
1. **Clone the repo**:
   ```bash
   git clone [https://github.com/eliasgirmah/weather_analytics_pro.git](https://github.com/eliasgirmah/weather_analytics_pro.git)
   cd weather_time_series_analytics