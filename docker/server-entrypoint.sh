#!/bin/sh

set -o errexit
set -o nounset

echo "Collect static..."
python manage.py collectstatic --noinput

echo "Migrate..."
python manage.py migrate --noinput

echo "Starting server..."
gunicorn 'config.wsgi' --bind=0.0.0.0:8000 --reload --reload-engine=poll
