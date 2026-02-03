from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from etl.extract import extract_sales_data, extract_weather_data
from etl.transform import clean_sales_data, merge_sales_weather
from etl.load import load_to_postgres


DATA_PATH = "/opt/airflow/data/LA_Retail_Sales.parquet"

# Shared storage for data between tasks
etl_data = {}


def extract_sales():
    """Extract sales data from parquet file"""
    sales_df = extract_sales_data(DATA_PATH)
    etl_data['sales_df'] = sales_df
    print(f"✅ Extracted {len(sales_df)} sales records")


def clean_sales():
    """Clean and transform sales data"""
    sales_df = etl_data['sales_df']
    cleaned_df = clean_sales_data(sales_df)
    etl_data['sales_df'] = cleaned_df
    print(f"✅ Cleaned sales data")


def extract_weather():
    """Extract weather data for sales dates"""
    sales_df = etl_data['sales_df']
    dates = sales_df["date"].dt.date.unique()
    weather_df = extract_weather_data(dates)
    etl_data['weather_df'] = weather_df
    print(f"✅ Extracted weather data for {len(dates)} dates")


def merge_data():
    """Merge sales and weather data"""
    sales_df = etl_data['sales_df']
    weather_df = etl_data['weather_df']
    final_df = merge_sales_weather(sales_df, weather_df)
    etl_data['final_df'] = final_df
    print(f"✅ Merged data: {len(final_df)} rows")


def load_data():
    """Load final data to PostgreSQL"""
    final_df = etl_data['final_df']
    load_to_postgres(final_df, "sales_weather")
    print(f"✅ Loaded {len(final_df)} rows to database")


with DAG(
    dag_id="sales_weather_etl",
    start_date=datetime(2024, 1, 1),
    schedule_interval="0 2 * * *",
    catchup=False,
    default_args={"retries": 2},
) as dag:

    extract_sales_task = PythonOperator(
        task_id="extract_sales_task",
        python_callable=extract_sales,
    )

    clean_sales_task = PythonOperator(
        task_id="clean_sales_task",
        python_callable=clean_sales,
    )

    extract_weather_task = PythonOperator(
        task_id="extract_weather_task",
        python_callable=extract_weather,
    )

    merge_data_task = PythonOperator(
        task_id="merge_data_task",
        python_callable=merge_data,
    )

    load_data_task = PythonOperator(
        task_id="load_data_task",
        python_callable=load_data,
    )

    
    extract_sales_task >> clean_sales_task >> extract_weather_task >> merge_data_task >> load_data_task