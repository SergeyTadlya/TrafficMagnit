# This docker file is used for local development via docker-compose
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY ./requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./docker/server-entrypoint.sh /server-entrypoint.sh
RUN sed -i 's/\r$//g' /server-entrypoint.sh
RUN chmod +x /server-entrypoint.sh

COPY ./ /app/