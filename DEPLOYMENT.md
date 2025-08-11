# 🚀 Deployment Guide

This guide covers various deployment options for the Wholesale Pharma Analytics Dashboard.

## 📋 Table of Contents
- [Local Development](#local-development)
- [Streamlit Cloud](#streamlit-cloud)
- [Docker Deployment](#docker-deployment)
- [AWS Deployment](#aws-deployment)
- [Google Cloud Platform](#google-cloud-platform)
- [Azure Deployment](#azure-deployment)

## 🏠 Local Development

### Quick Start
```bash
git clone https://github.com/yourusername/wholesale-pharma-analytics.git
cd wholesale-pharma-analytics
python setup.py  # Automated setup
```

### Manual Setup
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run app.py
```

## ☁️ Streamlit Cloud

### Prerequisites
- GitHub repository
- Streamlit Cloud account (free)

### Steps
1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub account
   - Select repository: `wholesale-pharma-analytics`
   - Main file path: `app.py`
   - Python version: `3.9`

3. **Configuration**
   Create `.streamlit/config.toml`:
   ```toml
   [server]
   headless = true
   port = 8501
   
   [browser]
   gatherUsageStats = false
   ```

## 🐳 Docker Deployment

### Create Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    software-properties-common \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip3 install -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run the application
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Create docker-compose.yml
```yaml
version: '3.8'

services:
  pharma-analytics:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./data:/app/data
      - ./exports:/app/exports
    environment:
      - STREAMLIT_SERVER_HEADLESS=true
      - STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
    restart: unless-stopped
```

### Deploy with Docker
```bash
# Build and run
docker-compose up -d

# Access dashboard
http://localhost:8501
```

## 🌩️ AWS Deployment

### Option 1: AWS EC2

1. **Launch EC2 Instance**
   ```bash
   # Amazon Linux 2
   sudo yum update -y
   sudo yum install -y python3 python3-pip git
   ```

2. **Clone and Setup**
   ```bash
   git clone https://github.com/yourusername/wholesale-pharma-analytics.git
   cd wholesale-pharma-analytics
   python3 -m pip install -r requirements.txt
   ```

3. **Run with systemd**
   Create `/etc/systemd/system/pharma-analytics.service`:
   ```ini
   [Unit]
   Description=Pharma Analytics Dashboard
   After=network.target
   
   [Service]
   Type=simple
   User=ec2-user
   WorkingDirectory=/home/ec2-user/wholesale-pharma-analytics
   ExecStart=/usr/bin/python3 -m streamlit run app.py --server.port=8501 --server.address=0.0.0.0
   Restart=always
   
   [Install]
   WantedBy=multi-user.target
   ```

   ```bash
   sudo systemctl enable pharma-analytics
   sudo systemctl start pharma-analytics
   ```

### Option 2: AWS ECS (Fargate)

1. **Push to ECR**
   ```bash
   # Create ECR repository
   aws ecr create-repository --repository-name pharma-analytics
   
   # Build and push
   docker build -t pharma-analytics .
   docker tag pharma-analytics:latest 123456789012.dkr.ecr.region.amazonaws.com/pharma-analytics:latest
   docker push 123456789012.dkr.ecr.region.amazonaws.com/pharma-analytics:latest
   ```

2. **Create ECS Task Definition** (task-definition.json)
   ```json
   {
     "family": "pharma-analytics",
     "networkMode": "awsvpc",
     "requiresCompatibilities": ["FARGATE"],
     "cpu": "256",
     "memory": "512",
     "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole",
     "containerDefinitions": [
       {
         "name": "pharma-analytics",
         "image": "123456789012.dkr.ecr.region.amazonaws.com/pharma-analytics:latest",
         "portMappings": [
           {
             "containerPort": 8501,
             "protocol": "tcp"
           }
         ],
         "essential": true
       }
     ]
   }
   ```

## 🌐 Google Cloud Platform

### Cloud Run Deployment

1. **Enable APIs**
   ```bash
   gcloud services enable run.googleapis.com
   gcloud services enable cloudbuild.googleapis.com
   ```

2. **Deploy**
   ```bash
   gcloud run deploy pharma-analytics \
     --source . \
     --port 8501 \
     --allow-unauthenticated \
     --region us-central1
   ```

### App Engine Deployment

1. **Create app.yaml**
   ```yaml
   runtime: python39
   
   env_variables:
     STREAMLIT_SERVER_PORT: 8080
     STREAMLIT_SERVER_HEADLESS: true
   
   automatic_scaling:
     min_instances: 0
     max_instances: 10
   ```

2. **Deploy**
   ```bash
   gcloud app deploy
   ```

## 🔷 Azure Deployment

### Azure Container Instances

1. **Create Resource Group**
   ```bash
   az group create --name pharma-analytics-rg --location eastus
   ```

2. **Deploy Container**
   ```bash
   az container create \
     --resource-group pharma-analytics-rg \
     --name pharma-analytics \
     --image your-registry/pharma-analytics:latest \
     --dns-name-label pharma-analytics-app \
     --ports 8501
   ```

### Azure App Service

1. **Create App Service Plan**
   ```bash
   az appservice plan create \
     --name pharma-analytics-plan \
     --resource-group pharma-analytics-rg \
     --sku B1 \
     --is-linux
   ```

2. **Create Web App**
   ```bash
   az webapp create \
     --resource-group pharma-analytics-rg \
     --plan pharma-analytics-plan \
     --name pharma-analytics-app \
     --deployment-container-image-name your-registry/pharma-analytics:latest
   ```

## 🔧 Environment Configuration

### Production Settings

Create `.streamlit/config.toml`:
```toml
[server]
headless = true
port = 8501
address = "0.0.0.0"
maxUploadSize = 200

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
```

### Environment Variables
```bash
# Set in your deployment environment
STREAMLIT_SERVER_HEADLESS=true
STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
STREAMLIT_SERVER_PORT=8501
```

## 🔒 Security Considerations

### Authentication
```python
# Add to app.py for basic auth
import streamlit_authenticator as stauth

authenticator = stauth.Authenticate(
    dict(st.secrets["credentials"]),
    st.secrets["cookie"]["name"],
    st.secrets["cookie"]["key"],
    st.secrets["cookie"]["expiry_days"]
)

name, authentication_status, username = authenticator.login("Login", "main")

if authentication_status == False:
    st.error("Username/password is incorrect")
elif authentication_status == None:
    st.warning("Please enter your username and password")
elif authentication_status:
    # Your app code here
    pass
```

### Secrets Management
Create `.streamlit/secrets.toml`:
```toml
[credentials]
usernames = ["admin", "user1"]
names = ["Administrator", "User One"]
passwords = ["$2b$12$...", "$2b$12$..."]  # Hashed passwords

[cookie]
name = "pharma_analytics_cookie"
key = "random_signature_key"
expiry_days = 30
```

## 📊 Monitoring & Logging

### Health Checks
```python
# Add to app.py
@st.cache
def health_check():
    return {"status": "healthy", "timestamp": datetime.now()}

# Endpoint for health checks
if st.query_params.get("health"):
    st.json(health_check())
```

### Application Insights (Azure)
```python
from applicationinsights import TelemetryClient

tc = TelemetryClient('your-instrumentation-key')
tc.track_event('PageView', {'page': 'dashboard'})
```

## 🚀 Performance Optimization

### Caching Strategy
```python
# Optimize caching
@st.cache_data(ttl=3600)  # Cache for 1 hour
def load_data():
    return pd.read_csv("data/wholesale_pharma_india_5000.csv")

@st.cache_resource
def load_model():
    return joblib.load("models/late_payment_model.pkl")
```

### Resource Limits
```yaml
# docker-compose.yml
services:
  pharma-analytics:
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
        reservations:
          cpus: '0.25'
          memory: 256M
```

## 🔄 CI/CD Pipeline

### GitHub Actions
```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Deploy to Streamlit Cloud
      run: |
        # Trigger deployment webhook
        curl -X POST ${{ secrets.STREAMLIT_WEBHOOK_URL }}
```

## 📝 Troubleshooting

### Common Issues

1. **Memory Issues**
   ```python
   # Reduce memory usage
   import gc
   gc.collect()
   
   # Use chunking for large datasets
   chunk_size = 1000
   for chunk in pd.read_csv("large_file.csv", chunksize=chunk_size):
       process_chunk(chunk)
   ```

2. **Port Issues**
   ```bash
   # Check port availability
   netstat -tulpn | grep :8501
   
   # Use different port
   streamlit run app.py --server.port 8502
   ```

3. **Permission Issues**
   ```bash
   # Fix file permissions
   chmod +x setup.py
   chown -R user:user /app
   ```

## 📞 Support

For deployment issues:
- 📧 Create an issue with deployment logs
- 🔍 Check the troubleshooting section
- 📚 Review platform-specific documentation

---

**Happy Deploying!** 🚀
