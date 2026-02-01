FROM apache/airflow:2.8.1

# If you need to install OS packages do it as root first:
USER root
# RUN apt-get update && apt-get install -y <packages> && rm -rf /var/lib/apt/lists/*

# Copy requirements as root (file copy is allowed)
COPY requirements.txt /requirements.txt

# Switch to the airflow user before running pip
USER airflow
RUN python -m pip install --no-cache-dir -r /requirements.txt

# Ensure default user for runtime
USER airflow