# 🚀 Deployment Guide

Complete guide for deploying AI Room Enhancement Tool to various platforms.

## 📋 Table of Contents

- [Docker Deployment](#docker-deployment)
- [Heroku Deployment](#heroku-deployment)
- [AWS Deployment](#aws-deployment)
- [Google Cloud Deployment](#google-cloud-deployment)
- [Azure Deployment](#azure-deployment)
- [DigitalOcean Deployment](#digitalocean-deployment)
- [Production Considerations](#production-considerations)

---

## 🐳 Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose installed

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ai-room-enhancement.git
cd ai-room-enhancement

# 2. Build and run with Docker Compose
docker-compose up -d

# 3. Access at http://localhost:5000
```

### Manual Docker Build

```bash
# Build the image
docker build -t ai-room-enhancement .

# Run the container
docker run -d \
  -p 5000:5000 \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/output:/app/output \
  --name ai-room-enhancement \
  ai-room-enhancement

# View logs
docker logs -f ai-room-enhancement

# Stop container
docker stop ai-room-enhancement
```

### Docker Hub Deployment

```bash
# Tag the image
docker tag ai-room-enhancement heymayankk/image-enhance-ai:latest

# Push to Docker Hub
docker push heymayankk/image-enhance-ai:latest

# Pull and run from Docker Hub
docker pull heymayankk/image-enhance-ai:latest
docker run -d -p 5000:5000 heymayankk/image-enhance-ai:latest
```

---

## 🟣 Heroku Deployment

### Prerequisites
- Heroku CLI installed
- Heroku account

### Deployment Steps

```bash
# 1. Login to Heroku
heroku login

# 2. Create a new Heroku app
heroku create ai-room-enhancement

# 3. Add Python buildpack
heroku buildpacks:set heroku/python

# 4. Set environment variables
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')

# 5. Create Procfile
echo "web: gunicorn app:app" > Procfile

# 6. Add gunicorn to requirements.txt
echo "gunicorn==21.2.0" >> requirements.txt

# 7. Deploy
git add .
git commit -m "Deploy to Heroku"
git push heroku main

# 8. Scale web dyno
heroku ps:scale web=1

# 9. Open app
heroku open
```

### Heroku with Docker

```bash
# 1. Login to Heroku Container Registry
heroku container:login

# 2. Create app
heroku create ai-room-enhancement

# 3. Build and push Docker image
heroku container:push web

# 4. Release the image
heroku container:release web

# 5. Open app
heroku open
```

---

## ☁️ AWS Deployment

### Option 1: AWS Elastic Beanstalk

```bash
# 1. Install EB CLI
pip install awsebcli

# 2. Initialize EB
eb init -p python-3.11 ai-room-enhancement --region us-east-1

# 3. Create environment
eb create ai-room-enhancement-env

# 4. Deploy
eb deploy

# 5. Open app
eb open

# 6. View logs
eb logs

# 7. Terminate environment (when done)
eb terminate ai-room-enhancement-env
```

### Option 2: AWS EC2

```bash
# 1. Launch EC2 instance (Ubuntu 22.04)
# 2. SSH into instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# 3. Install dependencies
sudo apt update
sudo apt install -y python3.11 python3-pip nginx

# 4. Clone repository
git clone https://github.com/yourusername/ai-room-enhancement.git
cd ai-room-enhancement

# 5. Install Python packages
pip3 install -r requirements.txt
pip3 install gunicorn

# 6. Create systemd service
sudo nano /etc/systemd/system/ai-room-enhancement.service

# Add:
[Unit]
Description=AI Room Enhancement Tool
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/ai-room-enhancement
ExecStart=/usr/local/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target

# 7. Start service
sudo systemctl start ai-room-enhancement
sudo systemctl enable ai-room-enhancement

# 8. Configure Nginx
sudo nano /etc/nginx/sites-available/ai-room-enhancement

# Add:
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}

# 9. Enable site
sudo ln -s /etc/nginx/sites-available/ai-room-enhancement /etc/nginx/sites-enabled/
sudo systemctl restart nginx
```

### Option 3: AWS ECS with Docker

```bash
# 1. Build and push Docker image to ECR
aws ecr create-repository --repository-name ai-room-enhancement
docker tag ai-room-enhancement:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/ai-room-enhancement:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/ai-room-enhancement:latest

# 2. Create ECS cluster, task definition, and service using AWS Console or CLI
```

---

## 🔵 Google Cloud Deployment

### Option 1: Google Cloud Run

```bash
# 1. Install gcloud CLI
# Follow: https://cloud.google.com/sdk/docs/install

# 2. Login
gcloud auth login

# 3. Set project
gcloud config set project YOUR_PROJECT_ID

# 4. Deploy to Cloud Run
gcloud run deploy ai-room-enhancement \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 2Gi

# 5. Get service URL
gcloud run services describe ai-room-enhancement --region us-central1 --format 'value(status.url)'
```

### Option 2: Google App Engine

```bash
# 1. Create app.yaml
cat > app.yaml << EOF
runtime: python311
entrypoint: gunicorn -b :$PORT app:app

instance_class: F4
automatic_scaling:
  max_instances: 10
EOF

# 2. Deploy
gcloud app deploy

# 3. Open app
gcloud app browse
```

### Option 3: Google Compute Engine

```bash
# 1. Create VM instance
gcloud compute instances create ai-room-enhancement \
  --machine-type=n1-standard-2 \
  --image-family=ubuntu-2204-lts \
  --image-project=ubuntu-os-cloud \
  --zone=us-central1-a

# 2. SSH and setup (similar to AWS EC2 steps)
gcloud compute ssh ai-room-enhancement --zone=us-central1-a
```

---

## 🔷 Azure Deployment

### Option 1: Azure App Service

```bash
# 1. Install Azure CLI
# Follow: https://docs.microsoft.com/en-us/cli/azure/install-azure-cli

# 2. Login
az login

# 3. Create resource group
az group create --name ai-room-enhancement-rg --location eastus

# 4. Create App Service plan
az appservice plan create \
  --name ai-room-enhancement-plan \
  --resource-group ai-room-enhancement-rg \
  --sku B1 \
  --is-linux

# 5. Create web app
az webapp create \
  --resource-group ai-room-enhancement-rg \
  --plan ai-room-enhancement-plan \
  --name ai-room-enhancement \
  --runtime "PYTHON:3.11"

# 6. Deploy code
az webapp deploy \
  --resource-group ai-room-enhancement-rg \
  --name ai-room-enhancement \
  --src-path . \
  --type zip

# 7. Browse
az webapp browse --name ai-room-enhancement --resource-group ai-room-enhancement-rg
```

### Option 2: Azure Container Instances

```bash
# 1. Create container registry
az acr create --resource-group ai-room-enhancement-rg \
  --name airoomenhancement --sku Basic

# 2. Build and push image
az acr build --registry airoomenhancement \
  --image ai-room-enhancement:latest .

# 3. Deploy container
az container create \
  --resource-group ai-room-enhancement-rg \
  --name ai-room-enhancement \
  --image airoomenhancement.azurecr.io/ai-room-enhancement:latest \
  --dns-name-label ai-room-enhancement \
  --ports 5000
```

---

## 🌊 DigitalOcean Deployment

### Option 1: App Platform

```bash
# 1. Install doctl
# Follow: https://docs.digitalocean.com/reference/doctl/how-to/install/

# 2. Authenticate
doctl auth init

# 3. Create app from GitHub repo
# Use DigitalOcean web console or:
doctl apps create --spec app-spec.yaml

# Create app-spec.yaml:
cat > app-spec.yaml << EOF
name: ai-room-enhancement
services:
  - name: web
    github:
      repo: yourusername/ai-room-enhancement
      branch: main
      deploy_on_push: true
    build_command: pip install -r requirements.txt
    run_command: gunicorn app:app
    http_port: 5000
    instance_count: 1
    instance_size_slug: basic-xs
EOF
```

### Option 2: Droplet

```bash
# 1. Create droplet
doctl compute droplet create ai-room-enhancement \
  --size s-2vcpu-4gb \
  --image ubuntu-22-04-x64 \
  --region nyc1

# 2. SSH and setup (similar to AWS EC2 steps)
```

---

## ⚙️ Production Considerations

### Environment Variables

```bash
# Create .env file for production
SECRET_KEY=your-secret-key-here
FLASK_ENV=production
MAX_FILE_SIZE=16777216
REPLICATE_API_TOKEN=your-token-if-using-replicate
```

### Security

1. **Use HTTPS** - Always use SSL/TLS certificates
2. **Set SECRET_KEY** - Generate a strong secret key
3. **Limit file uploads** - Enforce size and type restrictions
4. **Rate limiting** - Implement request rate limits
5. **Input validation** - Validate all user inputs
6. **Update dependencies** - Keep packages up to date

### Performance

1. **Use production WSGI server** - gunicorn, uWSGI, etc.
2. **Enable caching** - Cache AI model loading
3. **Use CDN** - For static files
4. **Optimize images** - Compress uploads
5. **Load balancing** - For high traffic
6. **Database** - Add Redis for session management

### Monitoring

```bash
# Install monitoring tools
pip install prometheus-flask-exporter
pip install sentry-sdk[flask]

# Add to app.py
from prometheus_flask_exporter import PrometheusMetrics
import sentry_sdk

sentry_sdk.init(dsn="your-sentry-dsn")
metrics = PrometheusMetrics(app)
```

### Scaling

```bash
# Gunicorn with multiple workers
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app:app

# With gevent for async
gunicorn -w 4 -k gevent -b 0.0.0.0:5000 app:app
```

### Backup

```bash
# Backup uploads and output
tar -czf backup-$(date +%Y%m%d).tar.gz uploads/ output/

# Automated backup script
#!/bin/bash
DATE=$(date +%Y%m%d)
tar -czf /backups/ai-room-enhancement-$DATE.tar.gz uploads/ output/
find /backups/ -name "*.tar.gz" -mtime +30 -delete
```

---

## 🎯 Quick Reference

| Platform | Cost | Ease | Scalability | Best For |
|----------|------|------|-------------|----------|
| **Heroku** | $$ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | Quick prototypes |
| **AWS EB** | $$$ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Enterprise apps |
| **GCP Run** | $$ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Containerized apps |
| **Azure** | $$$ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Microsoft ecosystem |
| **DigitalOcean** | $ | ⭐⭐⭐⭐ | ⭐⭐⭐ | Simple deployments |
| **Docker** | $ | ⭐⭐⭐ | ⭐⭐⭐⭐ | Any platform |

---

## 🆘 Troubleshooting

### Memory Issues
- Increase instance memory
- Reduce worker count
- Implement request queuing

### Timeout Errors
- Increase timeout settings
- Use async processing
- Add background jobs

### SSL Certificate
```bash
# Using Let's Encrypt
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

---

**Need Help?** Open an issue on GitHub or check our documentation!
