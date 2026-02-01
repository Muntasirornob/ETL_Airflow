from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from etl.extract import extract_sales_data, extract_weather_data
from etl.transform import clean_sales_data, merge_sales_weather
from etl.load import load_to_postgres


DATA_PATH = "/opt/airflow/data/LA_Retail_Sales.parquet"


def run_etl():
    sales_df = extract_sales_data(DATA_PATH)

    sales_df = clean_sales_data(sales_df)

    dates = sales_df["date"].dt.date.unique()
    weather_df = extract_weather_data(dates)

    final_df = merge_sales_weather(sales_df, weather_df)

    load_to_postgres(final_df, "sales_weather")


with DAG(
    dag_id="sales_weather_etl",
    start_date=datetime(2024, 1, 1),
    schedule_interval="0 2 * * *",
    catchup=False,
    default_args={"retries": 2},
) as dag:

    etl_task = PythonOperator(
        task_id="run_sales_weather_etl",
        python_callable=run_etl,
    )
