from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import folium
from folium.plugins import HeatMap
from sklearn.linear_model import LinearRegression
import random
import os
import webbrowser
import json

# =========================================================
# STEP 1: CHECK CURRENT DIRECTORY
# =========================================================

print("Current Working Directory:")
print(os.getcwd())

# =========================================================
# STEP 2: LOAD DATASET
# =========================================================

PROJECT_DIR = Path(__file__).resolve().parent

file_path = PROJECT_DIR / "cyber_crimes.csv"

data = pd.read_csv(file_path, sep="\t")

# =========================================================
# STEP 3: CLEAN DATA
# =========================================================

data.columns = data.columns.str.strip()

for col in data.columns:
    data[col] = data[col].astype(str).str.strip()

# =========================================================
# STEP 4: CONVERT YEAR COLUMNS
# =========================================================

years = ['2016', '2017', '2018']

for col in years:

    data[col] = pd.to_numeric(
        data[col],
        errors='coerce'
    )

# =========================================================
# STEP 5: STATE COORDINATES
# =========================================================

state_coordinates = {

    "karnataka": {
        "center": [15.3173, 75.7139],
        "min_lat": 11.5,
        "max_lat": 18.5,
        "min_lon": 74.0,
        "max_lon": 78.5,
        "zoom": 7
    },

    "kerala": {
        "center": [10.8505, 76.2711],
        "min_lat": 8.0,
        "max_lat": 12.8,
        "min_lon": 74.8,
        "max_lon": 77.5,
        "zoom": 7
    },

    "tamil nadu": {
        "center": [11.1271, 78.6569],
        "min_lat": 8.0,
        "max_lat": 13.5,
        "min_lon": 76.0,
        "max_lon": 80.5,
        "zoom": 7
    },

    "maharashtra": {
        "center": [19.7515, 75.7139],
        "min_lat": 15.5,
        "max_lat": 22.5,
        "min_lon": 72.5,
        "max_lon": 80.5,
        "zoom": 6
    },

    "andhra pradesh": {
        "center": [15.9129, 79.7400],
        "min_lat": 12.5,
        "max_lat": 19.5,
        "min_lon": 76.5,
        "max_lon": 84.5,
        "zoom": 7
    },

    "madhya pradesh": {
        "center": [23.4733, 77.9470],
        "min_lat": 21.0,
        "max_lat": 26.5,
        "min_lon": 74.0,
        "max_lon": 82.5,
        "zoom": 6
    },

    "jammu and kashmir": {
        "center": [33.7782, 76.5762],
        "min_lat": 32.0,
        "max_lat": 35.5,
        "min_lon": 73.5,
        "max_lon": 78.5,
        "zoom": 7
    }
}

# =========================================================
# STEP 6: LOAD GEOJSON FILE
# =========================================================

geojson_path = PROJECT_DIR / "india_states.geojson"

OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

with open(geojson_path, "r", encoding="utf-8") as file:

    india_states = json.load(file)

# =========================================================
# STEP 7: LOOP FOR MULTIPLE STATES
# =========================================================

while True:

    # =====================================================
    # ENTER STATE NAME
    # =====================================================

    state_name = input(
        "\nEnter State Name (or type EXIT to quit): "
    ).strip()

    # =====================================================
    # EXIT CONDITION
    # =====================================================

    if state_name.lower() == "exit":

        print("\nProgram Closed Successfully!")
        break

    # =====================================================
    # CHECK STATE AVAILABLE
    # =====================================================

    if state_name.lower() not in state_coordinates:

        print("\nHeatmap coordinates not available for this state.")
        continue

    # =====================================================
    # FILTER STATE DATA
    # =====================================================

    dataset_state = (
        data['State/UT']
        .str.lower()
        .str.replace("&", "and")
        .str.strip()
    )

    state_data = data[
        dataset_state == state_name.lower()
    ]

    # =====================================================
    # CHECK STATE FOUND
    # =====================================================

    if state_data.empty:

        print(f"\nERROR: {state_name} data not found!")
        print("\nAvailable State Names:")
        print(data['State/UT'].unique())
        continue

    print(f"\n{state_name} Data:")
    print(state_data)

    # =====================================================
    # PREPARE MACHINE LEARNING DATA
    # =====================================================

    values = state_data[years].iloc[0].values.astype(float)

    X = np.array([
        2016,
        2017,
        2018
    ]).reshape(-1, 1)

    y = values

    # =====================================================
    # TRAIN MODEL
    # =====================================================

    model = LinearRegression()

    model.fit(X, y)

    # =====================================================
    # FUTURE PREDICTIONS
    # =====================================================

    future_years = np.array([
        2019,
        2020,
        2021,
        2022,
        2023,
        2024,
        2025,
        2026,
        2027
    ]).reshape(-1, 1)

    predictions = model.predict(future_years)

    print("\nFuture Cyber Crime Predictions:\n")

    for year, value in zip(
        future_years.flatten(),
        predictions
    ):
        print(year, ":", int(value))

    # =====================================================
    # GET STATE INFO
    # =====================================================

    state_info = state_coordinates[state_name.lower()]

    # =====================================================
    # CREATE MAP
    # =====================================================

    print("\nCreating Heatmap...")

    crime_map = folium.Map(

        location=state_info["center"],

        zoom_start=state_info["zoom"],

        tiles='CartoDB positron'
    )

    # =====================================================
    # HIGHLIGHT SELECTED STATE
    # =====================================================

    folium.GeoJson(

        india_states,

        style_function=lambda feature: {

            'fillColor': 'transparent',

            'color': 'black'
            if feature['properties']['NAME_1']
            .lower()
            .replace("&", "and")
            == state_name.lower()
            else 'gray',

            'weight': 4
            if feature['properties']['NAME_1']
            .lower()
            .replace("&", "and")
            == state_name.lower()
            else 1,

            'fillOpacity': 0.1
        }

    ).add_to(crime_map)

    # =====================================================
    # GENERATE HEATMAP POINTS
    # =====================================================

    heat_data = []

    min_lat = state_info["min_lat"]
    max_lat = state_info["max_lat"]

    min_lon = state_info["min_lon"]
    max_lon = state_info["max_lon"]

    prediction_2027 = int(predictions[-1])

    num_points = int(prediction_2027 / 30)

    for i in range(num_points):

        lat = random.uniform(min_lat, max_lat)

        lon = random.uniform(min_lon, max_lon)

        intensity = random.uniform(0.4, 1.0)

        heat_data.append([
            lat,
            lon,
            intensity
        ])

    # =====================================================
    # ADD HEATMAP
    # =====================================================

    HeatMap(

        heat_data,

        radius=22,

        blur=18,

        max_zoom=10,

        gradient={

            0.2: 'blue',

            0.4: 'lime',

            0.6: 'yellow',

            0.8: 'orange',

            1.0: 'red'
        }

    ).add_to(crime_map)

    # =====================================================
    # SAVE HEATMAP
    # =====================================================

    heatmap_path = OUTPUT_DIR / f"{state_name}_heatmap.html"

    crime_map.save(heatmap_path)

    print("\nHeatmap Created Successfully!")

    # =====================================================
    # OPEN HEATMAP
    # =====================================================

    webbrowser.open(
        'file://' + os.path.realpath(heatmap_path)
    )

    # =====================================================
    # PREPARE GRAPH DATA
    # =====================================================

    all_years = [
        2016,
        2017,
        2018,
        2019,
        2020,
        2021,
        2022,
        2023,
        2024,
        2025,
        2026,
        2027
    ]

    all_values = list(y) + list(predictions)

    # =====================================================
    # CREATE BAR GRAPH
    # =====================================================

    print("\nDisplaying Bar Graph...")

    plt.figure(figsize=(14, 7))

    bars = plt.bar(
        all_years,
        all_values,
        color='red'
    )

    # =====================================================
    # ADD VALUES ABOVE BARS
    # =====================================================

    for bar in bars:

        height = bar.get_height()

        plt.text(
            bar.get_x() + bar.get_width()/2,
            height,
            f'{int(height)}',
            ha='center',
            va='bottom',
            fontsize=8
        )

    # =====================================================
    # GRAPH DETAILS
    # =====================================================

    plt.title(
        f"{state_name.title()} Cyber Crime Prediction (2016–2027)",
        fontsize=18,
        fontweight='bold'
    )

    plt.xlabel("Year", fontsize=14)

    plt.ylabel("Cyber Crime Cases", fontsize=14)

    plt.xticks(all_years)

    plt.grid(axis='y')

    # =====================================================
    # SAVE BAR GRAPH
    # =====================================================

    bargraph_path = OUTPUT_DIR / f"{state_name}_bargraph.png"

    plt.savefig(
        bargraph_path,
        bbox_inches='tight'
    )

    print("\nBar Graph Saved Successfully!")

    # =====================================================
    # SHOW GRAPH
    # =====================================================

    plt.show()

    # =====================================================
    # WAIT FOR NEXT STATE
    # =====================================================

    input(
        "\nAfter closing heatmap and graph, press ENTER for next state..."
    )