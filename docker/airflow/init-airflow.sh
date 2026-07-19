#!/usr/bin/env bash
set -e
set -x

echo "========== AIRFLOW INIT =========="

echo "Airflow Version"
airflow version

echo "Waiting for PostgreSQL..."

until airflow db check
do
    echo "Database not ready..."
    sleep 10
done

echo "Database ready."

echo "Running migration..."

airflow db migrate

echo "Creating admin user..."

airflow users create \
    --username "$AIRFLOW_ADMIN_USERNAME" \
    --firstname "$AIRFLOW_ADMIN_FIRSTNAME" \
    --lastname "$AIRFLOW_ADMIN_LASTNAME" \
    --role Admin \
    --email "$AIRFLOW_ADMIN_EMAIL" \
    --password "$AIRFLOW_ADMIN_PASSWORD" || true

echo "Initialization completed."