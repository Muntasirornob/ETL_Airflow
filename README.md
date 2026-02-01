# ETL Pipeline with Apache Airflow

## Overview
ETL pipeline orchestrated with Apache Airflow for processing sales and weather data.

## Architecture
- **Extract**: Data extraction from APIs/sources
- **Transform**: Data cleaning and transformation with Pandas
- **Load**: Loading into PostgreSQL database

## Prerequisites
- Docker Desktop
- Docker Compose

## Setup

1. Clone the repository
2. Copy `.env.example` to `.env` and fill in your credentials
3. Start services:
   ```bash
   docker-compose up --build
   ```
4. Access Airflow UI: http://localhost:8080

### Required Variables
```env
WEATHER_API_KEY=your_api_key_here
DB_HOST=postgres
DB_PORT=5432
DB_NAME=sales_db
DB_USER=your_username
DB_PASSWORD=your_password
```

## Project Structure
```
├── dags/              # Airflow DAG definitions
├── etl/               # ETL modules
├── config/            # Configuration files
├── data/              # Data storage
├── docker-compose.yml # Docker services
└── requirements.txt   # Python dependencies
```

## Environment Variables
See `.env.example` for required variables.

## Development
- Logs: `./logs`
- Database: PostgreSQL on port 5432
- Airflow UI: Port 8080