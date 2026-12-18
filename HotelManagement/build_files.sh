#!/usr/bin/env bash
set -e

echo "BUILD START"
python3 -m pip install -r requirements.txt
python3 manage.py collectstatic --noinput --clear
if [ -n "${DATABASE_URL:-}${POSTGRES_URL:-}" ]; then
  python3 manage.py migrate --noinput
fi
echo "BUILD END"
