
# Superstore Analytics Dashboard

An interactive dashboard built with Streamlit and PostgreSQL to analyze retail sales and profit trends.

## Project Goal

The goal of this project is to provide a real-time business intelligence tool that helps identify profitable trends and regional sales performance using the Superstore dataset.

## Requirements

The following Python libraries are required to run this project:

* streamlit
* pandas
* sqlalchemy
* psycopg2-binary
* matplotlib
* seaborn

## Setup and Installation

1. **Install Dependencies**
   Ensure you have a requirements.txt file in your folder containing the list above, then run:
   pip install -r requirements.txt
2. **Configure Database**
   Open your app.py file and update the connection string with your PostgreSQL password:
   engine = create_engine("postgresql+psycopg2://postgres:198237@localhost:5432/superstore_db")
3. **Run the Dashboard**
   Use the following command in your terminal to launch the app:
   streamlit run app.py

## Features

* **Live Database Connection** : Pulls data directly from PostgreSQL using SQLAlchemy.
* **Interactive Filtering** : Use the sidebar to filter the entire dashboard by Region and Product Category.
* **KPI Tracking** : Real-time calculation of Total Sales, Total Profit, and Profit Margin.
* **Trend & Distribution Analysis** : Visualizes monthly sales growth and the frequency distribution of profits.

## Key Insights

* **Regional Performance** : The dashboard identified specific regions with high sales volume but lower-than-average profit margins.
* **Profit Distribution** : Most orders fall within a consistent profit range, while a few high-value outliers significantly impact the total bottom line.
* **Seasonality** : Monthly trends reveal seasonal spikes, which are useful for future inventory and resource planning.
