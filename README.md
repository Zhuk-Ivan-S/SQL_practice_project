# SQL_practice_project
The repository is designed to demonstrate practical skills in the field of SQL

## 📌 Description

This project was created for educational purposes — to demonstrate the use of tools:
• Python (data cleaning, working with SQLite via sqlite3)
• SQL (basic queries, aggregations, groupings, filters)
• Looker Studio (dashboards, charts)
• PowerPoint (structured presentation of results)

## ⚠️ Important: 
The structure of this analysis is not a final business analysis. It is a demonstration of technical skills based on real Kaggle data.

## 📊 Data

Data taken from Kaggle: AutoScout24 Germany Used Cars Dataset (https://www.kaggle.com/datasets/ander289386/cars-germany)

Main fields:
• make — car brand
• model — model
• year — year of manufacture
• price — price (euro)
• hp — power (hp)
• fuel — fuel type
• gear — gearbox
• offerType — offer type (new / used)

## 🛠️ Stages of work
1. Import data from Kaggle into Python (pandas).
2. Preliminary cleaning:
• removing duplicates,
• filling gaps (for example, in hp - with fashion),
• exporting to auto_clean.csv.
3. Loading into SQLite (auto_clean as the main table).
4. SQL queries for analysis:
• distribution by fuel type,
• distribution by years,
• top 10 brands,
• the most expensive and cheapest cars,
• correlations between characteristics.
5. Visualization of results in Looker Studio (dashboard).
6. Presentation of results in PowerPoint.

## 📈 Key findings
• Most cars are gasoline, diesels are in second place.
• Most often sold are cars 5–10 years old.
• Market leaders in terms of number of ads are Volkswagen, BMW, Mercedes-Benz, Audi.
• The main segment is used cars in the middle price range.
• The price depends most on the year of manufacture and engine power.

## 🚀 How to reproduce
1. Clone the repository:

git clone https://github.com/Zhuk-Ivan-S/SQL_practice_project.git
cd SQL_practice_project

2. Install dependencies (Python 3.9+):
pip install requirements.txt

3. Launch the Jupiter for SQL project.ipynb notebook.
4. Create an SQLite database and execute SQL queries from the queries.sql file.
5. View visualizations:
• Looker Studio Dashboard (https://lookerstudio.google.com/s/iNuJ2ig5zTU)
• PowerPoint presentation (Presentation.pdf).

## 📂 Repository structure
--- code
    - SQL_and_visual.py   -  execution of the main code with SCL and Python
    - data_clean.py       -  сollection and cleaning date
--- data
    - autoscout24-german-dataset.csv
    - auto_clean.csv
--- result
    - Jupiter for SQL project.ipynb - Jupiter Notebook
    - Presentation.pdf              - Power Point Presentation
--- .gitignore
--- README.md
--- requirements.txt

## P.S 💡
## “Data analytics can be partially replaced by AI.
## But a data analyst who is AI-savvy will be almost impossible to replace.”
