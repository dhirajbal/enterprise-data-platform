FROM apache/airflow:2.11.0

USER root

RUN apt-get update && apt-get install -y \
    git \
    curl \
    build-essential \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*

USER airflow

COPY docker/airflow/requirements.txt /requirements.txt

RUN pip install --no-cache-dir -r /requirements.txt

COPY docker/airflow/init-airflow.sh /init-airflow.sh

USER root

RUN chmod +x /init-airflow.sh

USER airflow