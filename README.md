
# Data_AI_Week_1 Project

A Python-based ETL (Extract, Transform, Load) pipeline that automates the collection, processing, and storage of sales data from a csv file into a local database.

## Features

- **Data Extraction**: Retrieves  data for sales transactions.  
- **Data Transformation**: Ensures data consistency, handles missing values, and removes duplicates.  
- **Data Loading**: Stores the cleaned and processed data into a SQL database.  
- **Modular Architecture**: Separate extract, transform, and load steps for maintainability and scalability.  
- **Error Handling & Logging**: Implements robust logging and error management throughout the pipeline.   

## Learning Outcomes

Through this project, I gained hands-on experience with:

- **ETL Pipeline Design**: Building modular and maintainable data workflows.  
- **Python Data Handling**: Using libraries such as `pandas` and `SQLAlchemy` for data manipulation and database interaction.   
- **Data Quality Assurance**: Cleaning and transforming raw data for reliable analysis.  
- **Best Practices**: Implementing logging, error handling for production-ready code.  

## Folder Structure

```
Data_AI_Week_1/
├─ dataset/          
├─ docs/
├─ logs/             
├─ notebooks/
├─ sql/
├─ src/
│  ├─ extract.py
│  ├─ transform.py
│  ├─ load.py
│  └─ utils/
│     ├─ config.py
│     └─ logger.py
├─ tests/
│  ├─ test_extract.py
│  ├─ test_transform.py
│  ├─ test_load.py
├─ config.env         
├─ main.py
├─ LICENSE        
├─ README.md
└─ requirements.txt

```


## Data Flow
![Data Flow Diagram](docs/data_flow_diagram.png)

- **Extraction**: Fetches data from a csv file and stores it in memory as a panda DataFrame.  
- **Transformation**: Transforms the panda Dataframe, handles missing values, removes duplicates, etc.  
- **Loading**: Writes DataFrame into SQL database tables (`sales_transactions`).  

## Usage

### 1. Clone the Repository
```bash
git clone https://platform.zone01.gr/git/ckosmato/ Data_AI_Week_1
cd weather-etl
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `config.env` file with the file path and database info.

Example:
```
FILE_PATH=dataset/
DB_NAME =your_host_name
DB_PASSWORD=your_postgres_password
```

### 4. Run the ETL Pipeline
```bash
python main.py
```

- Logs will be saved in `logs/etl.log`.  
- Raw csv files will be saved in `dataset`.  
- Transformed data will be loaded into your SQL database tables.  

## Sample Output

Example of a transformed `sales_transactions` table:

![Sample](docs/sample_output.png)

## Dependencies

- `pandas`
- `SQLAlchemy`
- `numpy`
- `python-dotenv`
- `psycopg2`

