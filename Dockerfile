# Use Python 3.11 slim image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
ENV DEBIAN_FRONTEND=noninteractive

# Install Nginx and other dependencies
RUN sed -i 's/deb.debian.org/mirrors.aliyun.com/g' /etc/apt/sources.list.d/debian.sources || \
    sed -i 's/deb.debian.org/mirrors.aliyun.com/g' /etc/apt/sources.list
RUN apt-get update && apt-get install -y --no-install-recommends \
    nginx \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Set Workdir
WORKDIR /app

# Copy requirements and install
COPY repo/backend/requirements.txt /app/backend/requirements.txt
RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

# Copy project files from repo directory to /app
COPY repo/ /app/

# Configure Nginx
# Update nginx.conf to use localhost instead of 'backend'
RUN sed -i 's/http:\/\/backend:12895/http:\/\/127.0.0.1:12895/g' /app/nginx.conf
RUN cp /app/nginx.conf /etc/nginx/sites-available/default
RUN rm -f /etc/nginx/sites-enabled/default && ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default

# Create necessary directories for Flask
RUN mkdir -p /app/backend/instance /app/backend/app/static/uploads && chmod 777 /app/backend/app/static/uploads

# Expose ports
EXPOSE 32895 12895

# Entry point script
RUN echo "#!/bin/bash\n\
cd /app/backend\n\
python seed.py\n\
gunicorn --bind 127.0.0.1:12895 'run:app' & \n\
echo \"Starting Nginx...\"\n\
nginx -g 'daemon off;'" > /app/entrypoint.sh

RUN chmod +x /app/entrypoint.sh

ENTRYPOINT ["/app/entrypoint.sh"]
