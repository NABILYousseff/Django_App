#!/bin/sh

set -e

echo "[*] Applying migration"
python manage.py migrate --noinput

echo "[*] Collecting static files"
python manage.py collectstatic --noinput

if [ "$LOAD_FIXTURES" = "1" ]; then
echo "[*] Load fixtures"
python manage.py loaddata some_data

fi

echo "[*] Starting gunicorn"
exec gunicorn --bind 0.0.0.0:8000 mysite.wsgi
