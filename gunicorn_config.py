"""
Gunicorn configuration file for Movie Magic production deployment
"""

import os
import multiprocessing

# Server socket
bind = os.environ.get('BIND', '127.0.0.1:8000')
backlog = 2048

# Worker processes
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = 'sync'
worker_connections = 1000
timeout = 30
keepalive = 2

# Logging
accesslog = '/var/log/gunicorn/access.log'
errorlog = '/var/log/gunicorn/error.log'
loglevel = 'info'
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s"'

# Process naming
proc_name = 'movie_magic'

# Server mechanics
daemon = False
umask = 0
user = None
group = None
tmp_upload_dir = None

# Application
wsgi_app = 'main:app'
reload = os.environ.get('FLASK_ENV') == 'development'
