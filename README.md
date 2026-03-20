# 🚦 Traffic Violations Insight Dashboard

## 📌 Project Overview

The **Traffic Violations Insight Dashboard** is a data analytics project designed to transform large-scale, real-world traffic violation data (~2 million records) into actionable insights.

This project demonstrates end-to-end capabilities including:

* Data Cleaning & Preprocessing
* Exploratory Data Analysis (EDA)
* Database Integration using SQLite
* Interactive Dashboard Development using Streamlit

The system enables users to explore patterns in traffic violations, identify high-risk zones, and analyze demographic and vehicle-related trends.

---

## 🎯 Objectives

* Clean and preprocess raw traffic violation data
* Store optimized data in a relational database (SQLite)
* Perform analytical queries using SQL
* Build an interactive dashboard for real-time insights
* Enable filtering and exploration of large datasets efficiently

---

## 🚀 Key Features

### 📊 Interactive Dashboard

* Multi-tab layout for structured insights:

  * Overview
  * Time Trends
  * Demographics
  * Location Insights
  * Filtered Data Explorer

### 🔍 Advanced Filtering System

* Filter data by:
  * Location
  * Vehicle type
  * Gender
  * Race
  * Violation category
* Controlled execution using **Apply Filters button**

### 📈 Data Insights

* Total number of violations
* Violations involving accidents
* High-risk locations (hotspots)
* Most frequent vehicle makes and models
* Violation distribution patterns
* Demographic analysis (Gender & Race)
* Time-based trends (hour-wise analysis)

---

## ⚡ Performance Optimization

To handle large-scale data efficiently:

* Used **SQLite aggregation queries (GROUP BY)** instead of loading full dataset
* Implemented **Streamlit caching (`@st.cache_data`)**
* Applied **LIMIT clauses** to control data volume
* Created **database indexes** for faster filtering
* Used **form-based filtering** to prevent unnecessary re-execution

---

## 🛠 Tech Stack

| Category      | Tools Used          |
| ------------- | ------------------- |
| Programming   | Python              |
| Data Handling | Pandas, NumPy       |
| Visualization | Seaborn, Matplotlib |
| Database      | SQLite              |
| Dashboard     | Streamlit           |

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/traffic-violations-dashboard.git
cd traffic-violations-dashboard
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Streamlit App

```bash
streamlit run app.py
```

---

## 🔍 Key Insights Generated

* Identification of **peak violation hours**
* Detection of **high-risk locations**
* Analysis of **driver demographics**
* Trends in **vehicle types and models**
* Distribution of **violation categories**

---

## 💡 Challenges Solved

* Efficient handling of **2M+ records**
* Optimizing SQL queries for performance
* Preventing UI lag using controlled filtering
* Managing inconsistent real-world data formats

---

## 🚀 Future Enhancements

* Integration with MySQL/PostgreSQL
* Geospatial heatmaps for hotspot detection
* Deployment on Streamlit Cloud
* Real-time data integration
* Advanced ML-based violation prediction

---

## 👩‍💻 Author

**Rucha K**

---

## ⭐ Acknowledgements

This project was built as part of a data analytics learning journey, focusing on real-world problem-solving using Python, SQL, and Streamlit.

---

## 📌 License

This project is for educational purposes.
