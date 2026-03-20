import streamlit as st
import pandas as pd
import sqlite3

conn = sqlite3.connect("traffic_violations.db")
cursor = conn.cursor()

cursor.execute('CREATE INDEX IF NOT EXISTS idx_location ON violations(Location)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_vehicle ON violations(VehicleType)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_gender ON violations(Gender)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_race ON violations(Race)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_violation ON violations("Violation Type")')

conn.commit()
conn.close()


@st.cache_data(ttl=600)
def get_total_violations():
    conn = sqlite3.connect("traffic_violations.db")
    query = "SELECT COUNT(*) as total FROM violations"
    df = pd.read_sql(query, conn)
    conn.close()
    return df["total"][0]

@st.cache_data(ttl=600)
def get_accident_violations():
    conn = sqlite3.connect("traffic_violations.db")
    
    query = """
    SELECT COUNT(*) as total 
    FROM violations
    WHERE Accident = 'Yes'
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    return df["total"][0]

@st.cache_data(ttl=600)
def get_high_risk_zones():
    conn = sqlite3.connect("traffic_violations.db")
    
    query = """
    SELECT Location, COUNT(*) as count
    FROM violations
    GROUP BY Location
    ORDER BY count DESC
    LIMIT 10
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    return df

@st.cache_data(ttl=600)
def get_top_vehicle_makes():
    conn = sqlite3.connect("traffic_violations.db")
    
    query = """
    SELECT Make, COUNT(*) as count
    FROM violations
    GROUP BY Make
    ORDER BY count DESC
    LIMIT 10
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    return df

@st.cache_data(ttl=600)
def get_top_vehicle_models():
    conn = sqlite3.connect("traffic_violations.db")
    
    query = """
    SELECT Model, COUNT(*) as count
    FROM violations
    GROUP BY Model
    ORDER BY count DESC
    LIMIT 10
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    return df

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Overview",
    "⏱ Time Trends",
    "👥 Demographics",
    "📍 Location Insights",
    "🔍 Filtered Data Explorer"
])
with tab1:

    st.subheader("📊 Key Insights")


    total = get_total_violations()
    accidents = get_accident_violations()

    col1, col2 = st.columns(2)

    col1.metric("Total Violations", total)
    col2.metric("Accident Cases", accidents)

    import seaborn as sns
    import matplotlib.pyplot as plt

    st.subheader("📍 High Risk Zones")

    zones = get_high_risk_zones()

    plt.figure(figsize=(8,5))
    sns.barplot(data=zones, x="count", y="Location")

    st.pyplot(plt)

    st.subheader("🚗 Top Vehicle Makes")

    makes = get_top_vehicle_makes()

    plt.figure(figsize=(8,5))
    sns.barplot(data=makes, x="count", y="Make")

    st.pyplot(plt)

    st.subheader("🚙 Top Vehicle Models")

    models = get_top_vehicle_models()

    plt.figure(figsize=(8,5))
    sns.barplot(data=models, x="count", y="Model")

    st.pyplot(plt)

    st.subheader("📊 Violation Type Distribution")

    query = """
    SELECT "Violation Type", COUNT(*) as Count
    FROM violations
    GROUP BY "Violation Type"
    ORDER BY Count DESC
    LIMIT 10
    """

    df_v = pd.read_sql(query, sqlite3.connect("traffic_violations.db"))

    import seaborn as sns
    import matplotlib.pyplot as plt

    plt.figure(figsize=(8,5))
    sns.barplot(data=df_v, x="Count", y="Violation Type")

    st.pyplot(plt)

with tab2:
    st.subheader("⏰ Violations by Hour")

    query_hour = """
    SELECT 
        STRFTIME('%H', "Time Of Stop") as Hour,
        COUNT(*) as Count
    FROM violations
    GROUP BY Hour
    ORDER BY Hour
    """

    df_time = pd.read_sql(query_hour, sqlite3.connect("traffic_violations.db"))

    plt.figure()
    sns.lineplot(data=df_time, x="Hour", y="Count", marker="o")

    st.pyplot(plt)

    # st.subheader("📅 Violations by Month")

    # query_month = """
    # SELECT 
    #     STRFTIME('%m', "Date Of Stop") as month,
    #     COUNT(*) as count
    # FROM violations
    # GROUP BY month
    # ORDER BY month
    # """

    # df_month = pd.read_sql(query_month, sqlite3.connect("traffic_violations.db"))
    
    # sns.barplot(data=df_month, x="month", y="count")
    # st.pyplot(plt)
with tab3:
    st.subheader("👤 Violations by Gender")

    query_gender = """
    SELECT Gender, COUNT(*) as Count
    FROM violations
    GROUP BY Gender
    """

    df_gender = pd.read_sql(query_gender, sqlite3.connect("traffic_violations.db"))
    plt.clf() 
    sns.barplot(data=df_gender, x="Gender", y="Count")
    st.pyplot(plt)

    st.subheader("🧬 Violations by Race")

    query = """
    SELECT Race, COUNT(*) as count
    FROM violations
    GROUP BY Race
    ORDER BY count DESC
    LIMIT 10
    """

    df_race = pd.read_sql(query, sqlite3.connect("traffic_violations.db"))
    plt.clf()   
    plt.figure(figsize=(10,5))
    sns.barplot(data=df_race, x="Race", y="count")
    plt.xticks(rotation=45)

    st.pyplot(plt)


with tab4:
    st.subheader("📍 Top Locations")

    query = """
    SELECT Location, COUNT(*) as count
    FROM violations
    GROUP BY Location
    ORDER BY count DESC
    LIMIT 10
    """

    df_loc = pd.read_sql(query, sqlite3.connect("traffic_violations.db"))
    plt.clf()   
    sns.barplot(data=df_loc, x="count", y="Location")
    st.pyplot(plt)

    st.subheader("🗺 Violation Map")

    query = """
    SELECT Latitude AS LATITUDE, Longitude AS LONGITUDE
    FROM violations
    WHERE Latitude IS NOT NULL AND Longitude IS NOT NULL
    LIMIT 5000
    """

    df_map = pd.read_sql(query, sqlite3.connect("traffic_violations.db"))

    st.map(df_map)
 
with tab5:


    @st.cache_data(ttl=300)
    #def get_filtered_data(start_date, end_date, location, vehicle, gender, race, violation):
    def get_filtered_data( location, vehicle, gender, race, violation):
        conn = sqlite3.connect("traffic_violations.db")

        query = """
        SELECT 
           
            Location,
            VehicleType,
            Gender,
            Race,
            "Violation Type",
            Latitude,
            Longitude,
            Make,
            Model
        FROM violations
        WHERE 1=1
        """

        # if start_date and end_date:
        #     query += f""" AND "Date Of Stop" >= '{start_date}' 
        #                 AND "Date Of Stop" <= '{end_date}' """

        if location != "All":
            query += f" AND Location = '{location}'"

        if vehicle != "All":
            query += f" AND VehicleType = '{vehicle}'"

        if gender != "All":
            query += f" AND Gender = '{gender}'"

        if race != "All":
            query += f" AND Race = '{race}'"

        if violation != "All":
            query += f' AND "Violation Type" = "{violation}"'

        query += " LIMIT 1000"   # keep UI fast

        df = pd.read_sql(query, conn)
        # df["Date Of Stop"] = pd.to_datetime(df["Date Of Stop"], errors="coerce")
        # df["Date Of Stop"] = df["Date Of Stop"].dt.strftime("%Y-%m-%d")
        conn.close()
        return df
   
    st.subheader("🔍 Filtered Data Explorer")

    st.markdown("Use filters to explore specific traffic violation records.")

    with st.form("filters"):

        st.header("🔍 Filters")

        conn = sqlite3.connect("traffic_violations.db")

        location = st.selectbox("Location",
            ["All"] + list(pd.read_sql("SELECT DISTINCT Location FROM violations", conn)["Location"].dropna())
        )

        vehicle = st.selectbox("Vehicle Type",
            ["All"] + list(pd.read_sql("SELECT DISTINCT VehicleType FROM violations", conn)["VehicleType"].dropna())
        )

        gender = st.selectbox("Gender",
            ["All"] + list(pd.read_sql("SELECT DISTINCT Gender FROM violations", conn)["Gender"].dropna())
        )

        race = st.selectbox("Race",
            ["All"] + list(pd.read_sql("SELECT DISTINCT Race FROM violations", conn)["Race"].dropna())
        )

        violation = st.selectbox("Violation Type",
            ["All"] + list(pd.read_sql('SELECT DISTINCT "Violation Type" FROM violations', conn)["Violation Type"].dropna())
        )

        conn.close()

        submit_button = st.form_submit_button("Apply Filters")
    

        # Load filtered data
        if submit_button:
            filtered_df = get_filtered_data(
                # start_date,
                # end_date,
                location,
                vehicle,
                gender,
                race,
                violation
            )
            st.success("Filters Applied ✅")

            st.write("Total Records:", len(filtered_df))
            st.dataframe(filtered_df, use_container_width=True)

            
            st.subheader("Quick Insights")

            col1, col2 = st.columns(2)

            col1.metric("Unique Violations", filtered_df["Violation Type"].nunique())
            col2.metric("Unique Locations", filtered_df["Location"].nunique())
            
        else:
            st.info("👈 Select filters and click 'Apply Filters'")





   

    