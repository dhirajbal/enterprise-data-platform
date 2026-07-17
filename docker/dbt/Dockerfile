FROM python:3.12-slim

WORKDIR /usr/app

RUN apt-get update && \
    apt-get install -y git gcc build-essential && \
    rm -rf /var/lib/apt/lists/*

COPY docker/dbt/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["bash"]