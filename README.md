# Spatio-Temporal Crime Hotspot Evolution Prediction

A Python-based project for analyzing historical cybercrime data, predicting future crime trends, and visualizing illustrative hotspot distributions across selected Indian states.

## 📌 Project Overview

This project analyzes historical cybercrime data for selected Indian states and uses Machine Learning to estimate future cybercrime trends from previous years.

It also generates geographical heatmaps and bar graphs to visualize the results.

## 🎯 Objectives

- Analyze historical cybercrime data.
- Study year-wise crime trends.
- Predict future cybercrime cases using Linear Regression.
- Generate geographical heatmap visualizations.
- Compare historical data with predicted values.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Folium
- Scikit-learn
- GeoJSON

## 📂 Project Structure

```text
Crime-Hotspot-Evolution-Prediction/
│
├── crime.py
├── cyber_crimes.csv
├── india_states.geojson
├── requirements.txt
│
└── outputs/
    └── Generated graphs and visualizations
```

## ⚙️ Project Implementation

1. **Data Loading:** Reads historical cybercrime data from a CSV file.
2. **Data Preprocessing:** Cleans the dataset and converts year-wise values into numerical format.
3. **State Selection:** Allows users to select a state for analysis.
4. **Prediction:** Uses Scikit-learn Linear Regression with historical data from 2016–2018 to estimate values for 2019–2027.
5. **Heatmap Generation:** Uses Folium to create illustrative geographical heatmaps.
6. **Graph Visualization:** Uses Matplotlib to display historical and predicted crime values.

## 📊 Output and Visualizations

The project generates:

- Interactive geographical heatmaps in HTML format.
- Bar graphs comparing historical and predicted cybercrime values.
- State-wise prediction results.

Generated output files are saved in the `outputs` folder.

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/surabhivishwadnya-sys/Crime-Hotspot-Evolution-Prediction.git
```

### 2. Open the project directory

```bash
cd Crime-Hotspot-Evolution-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Python program

```bash
python crime.py
```

### 5. Enter a state name

For example:

```text
karnataka
```

Type `EXIT` to close the program.

## ⚠️ Limitations

- Predictions are based on only three historical years (2016–2018).
- Linear Regression is used for prediction; a deep-learning model is not currently implemented.
- Heatmap coordinates and intensity values are randomly generated within predefined state boundaries. They are illustrative and do not represent verified crime locations.
- Predictions should be treated as estimates, not actual future crime statistics.

## 📸 Project Screenshots

### Karnataka Crime Heatmap
![Karnataka Heatmap](karnataka-heatmap.png)

### Cybercrime Prediction Bar Graph
![Karnataka Bar Graph](karnataka-bargraph.png)

### Python Program Output
![Program Output](program-output.png)

## 👩‍💻 Developer

**Surabhi R Vishwadnya**

Electronics and Communication Engineering Student  
SDM College of Engineering and Technology, Dharwad

[LinkedIn](https://www.linkedin.com/in/surabhi-vishwadnya-4b8408380)

---

**Academic Project – Team Project**

This project was undertaken as part of my academic curriculum at SDM College of Engineering and Technology, Dharwad, in collaboration with my team members.
