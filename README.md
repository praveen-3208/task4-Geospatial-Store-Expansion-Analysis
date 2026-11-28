

\# Geospatial Store Expansion Analysis 🗺️



A Python-based geospatial analytics project that visualizes customer distribution, demand hotspots, existing store coverage, and potential new retail store locations.



\## Project Objective



Analyze customer and sales data geographically to identify potential expansion locations where demand is strong and existing store coverage is limited.



\## Features



\- Customer geographic distribution visualization

\- Customer demand heatmap

\- Existing store location mapping

\- City-level sales and demand analysis

\- Expansion opportunity identification

\- Interactive maps using Folium



\## Technologies Used



\- Python

\- Pandas

\- Folium

\- HTML

\- CSV

\- Geographic visualization



\## Project Structure



```text

Geospatial\_Store\_Expansion/

│

├── generate\_data.py

├── analysis.py

├── visualizations.py

├── store\_map.py

├── demand\_heatmap.py

├── expansion\_analysis.py

├── expansion\_map.py

│

├── customer\_sales.csv

├── existing\_stores.csv

├── city\_analysis.csv

├── expansion\_opportunity\_analysis.csv

├── recommended\_expansion\_cities.csv

│

├── store\_customer\_map.html

├── customer\_demand\_heatmap.html

├── expansion\_opportunity\_map.html

│

├── final\_report.md

└── README.md

```



\## Expansion Recommendations



| City | Customers | Total Demand | Priority |

|---|---:|---:|---|

| Austin | 56 | 591.23 | High |

| Seattle | 59 | 457.07 | Medium |

| Denver | 53 | 284.63 | Medium |



Austin was identified as the highest-priority expansion candidate in this analysis.



\## Visualizations



\### Customer Demand Heatmap

Displays geographic customer demand hotspots.



\### Store Coverage Map

Shows existing store locations and customer distribution.



\### Expansion Opportunity Map

Displays existing stores, proposed expansion cities, and demand hotspots together.



\## How to Run



\### 1. Install dependencies



```bash

pip install pandas folium

```



\### 2. Run the analysis



```bash

python generate\_data.py

python analysis.py

python visualizations.py

python store\_map.py

python demand\_heatmap.py

python expansion\_analysis.py

python expansion\_map.py

```



\### 3. Open the interactive maps



Open the generated HTML map files in your web browser.



\## Important Note



This project uses simulated data for demonstration and educational purposes. Expansion recommendations are not based on actual commercial market data.



\## Author



Praveen G



