#!/bin/bash

python manage.py migrate
gunicorn --bind 0.0.0.0:8001 --workers 3 config.wsgi:application
