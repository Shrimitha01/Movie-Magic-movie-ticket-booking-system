# Movie Magic - Deployment Guide

Complete step-by-step guide for deploying Movie Magic on AWS EC2.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [AWS Setup](#aws-setup)
3. [EC2 Deployment](#ec2-deployment)
4. [Security Configuration](#security-configuration)
5. [Monitoring](#monitoring)
6. [Troubleshooting](#troubleshooting)

## Prerequisites

### AWS Account Requirements

- AWS Account with admin/developer access
- EC2 service enabled
- DynamoDB service enabled
- SNS service enabled
- CloudWatch access

### Local Tools

- AWS CLI v2 installed and configured
- SSH client
- Git
- Terminal/Command prompt access

## AWS Setup

### 1. Create DynamoDB Tables

All tables must have `us-east-1` region (or your preferred region).

#### Users Table

```bash
aws dynamodb create-table \
  --table-name MovieMagic_Users \
  --attribute-definitions AttributeName=UserID,AttributeType=S \
  --key-schema AttributeName=UserID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --region us-east-1
```

#### Movies Table

```bash
aws dynamodb create-table \
  --table-name MovieMagic_Movies \
  --attribute-definitions AttributeName=MovieID,AttributeType=S \
  --key-schema AttributeName=MovieID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --region us-east-1
```

#### Theaters Table

```bash
aws dynamodb create-table \
  --table-name MovieMagic_Theaters \
  --attribute-definitions AttributeName=TheaterID,AttributeType=S \
  --key-schema AttributeName=TheaterID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --region us-east-1
```

#### Bookings Table

```bash
aws dynamodb create-table \
  --table-name MovieMagic_Bookings \
  --attribute-definitions \
    AttributeName=BookingID,AttributeType=S \
    AttributeName=UserID,AttributeType=S \
  --key-schema \
    AttributeName=BookingID,KeyType=HASH \
    AttributeName=UserID,KeyType=RANGE \
  --billing-mode PAY_PER_REQUEST \
  --region us-east-1
```

### 2. Create SNS Topic

```bash
aws sns create-topic \
  --name movie-magic-notifications \
  --region us-east-1
```

```bash
# Get the topic ARN from the output
export SNS_TOPIC_ARN="arn:aws:sns:us-east-1:YOUR_ACCOUNT_ID:movie-magic-notifications"
```

### 3. Subscribe Email to SNS Topic

```bash
aws sns subscribe \
  --topic-arn $SNS_TOPIC_ARN \
  --protocol email \
  --notification-endpoint your-email@example.com \
  --region us-east-1
```

Confirm the subscription from your email inbox.

### 4. Create IAM User for Application

Create an IAM user with minimal required permissions.

```bash
# Create user
aws iam create-user --user-name movie-magic-app

# Create access key
aws iam create-access-key --user-name movie-magic-app
```

Save the Access Key ID and Secret Access Key.

### 5. Attach Permissions to IAM User

Create inline policy:

```bash
cat > policy.json << 'EOF'
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "dynamodb:GetItem",
        "dynamodb:PutItem",
        "dynamodb:UpdateItem",
        "dynamodb:Query",
        "dynamodb:Scan",
        "dynamodb:DeleteItem"
      ],
      "Resource": "arn:aws:dynamodb:us-east-1:*:table/MovieMagic_*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "sns:Publish"
      ],
      "Resource": "arn:aws:sns:us-east-1:*:movie-magic-notifications"
    },
    {
      "Effect": "Allow",
      "Action": [
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents"
      ],
      "Resource": "arn:aws:logs:*:*:*"
    }
  ]
}
EOF

# Attach policy
aws iam put-user-policy \
  --user-name movie-magic-app \
  --policy-name MovieMagicAppPolicy \
  --policy-document file://policy.json
```

## EC2 Deployment

### 1. Launch EC2 Instance

```bash
# Use AWS Console or CLI
aws ec2 run-instances \
  --image-id ami-0c55b159cbfafe1f0 \
  --instance-type t3.micro \
  --key-name your-key-pair \
  --security-groups default \
  --region us-east-1 \
  --user-data file://deployment/setup_ec2.sh
```

Or use AWS Console:
1. EC2 Dashboard → Instances → Launch Instance
2. Select Ubuntu 20.04 LTS AMI
3. Instance type: t3.micro (eligible for free tier)
4. Configure security groups (see below)
5. Launch with key pair

### 2. Connect to Instance

```bash
# Get instance IP from console or:
aws ec2 describe-instances --region us-east-1

# SSH into instance
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

### 3. Run Setup Script

```bash
# SSH into instance first (see above)

# Make script executable
chmod +x deployment/setup_ec2.sh

# Run setup
bash deployment/setup_ec2.sh

# This will:
# - Update system packages
# - Install dependencies
# - Create virtual environment
# - Set up Gunicorn service
# - Configure Nginx
# - Create log directories
```

### 4. Configure Application

```bash
# Edit environment file
nano .env

# Update with:
# - AWS credentials (from IAM user)
# - SNS topic ARN
# - Secret key
# - Other settings
```

### 5. Initialize Database and Seed Data

```bash
# Activate virtual environment
source venv/bin/activate

# Initialize DynamoDB tables
python main.py init-db

# Seed sample data
python main.py seed-data

# Deactivate environment
deactivate
```

### 6. Start Application

```bash
# Start Gunicorn service
sudo systemctl start movie_magic

# Enable to start on boot
sudo systemctl enable movie_magic

# Check status
sudo systemctl status movie_magic

# View logs
sudo journalctl -u movie_magic -f
```

## Security Configuration

### AWS Security Groups

Create security group with these rules:

**Inbound Rules:**
- Type: HTTP, Protocol: TCP, Port: 80, Source: 0.0.0.0/0
- Type: HTTPS, Protocol: TCP, Port: 443, Source: 0.0.0.0/0
- Type: SSH, Protocol: TCP, Port: 22, Source: YOUR_IP/32

**Outbound Rules:**
- Allow all (default)

```bash
# Create security group
aws ec2 create-security-group \
  --group-name movie-magic-sg \
  --description "Movie Magic Application Security Group" \
  --vpc-id vpc-xxxxx \
  --region us-east-1

# Add inbound rules
aws ec2 authorize-security-group-ingress \
  --group-id sg-xxxxx \
  --protocol tcp \
  --port 80 \
  --cidr 0.0.0.0/0 \
  --region us-east-1

aws ec2 authorize-security-group-ingress \
  --group-id sg-xxxxx \
  --protocol tcp \
  --port 443 \
  --cidr 0.0.0.0/0 \
  --region us-east-1
```

### Enable HTTPS with Let's Encrypt

```bash
# SSH into instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# Install Certbot
sudo apt-get install -y certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx \
  -d your-domain.com \
  --non-interactive \
  --agree-tos \
  --email your-email@example.com

# Auto-renewal
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

### Update Nginx for HTTPS

```bash
# Edit nginx configuration
sudo nano /etc/nginx/sites-available/movie-magic

# Uncomment HTTPS section and update server name

# Test and reload
sudo nginx -t
sudo systemctl reload nginx
```

## Monitoring

### CloudWatch Configuration

1. Go to CloudWatch console
2. Create log group: `/aws/ec2/movie-magic`
3. Create dashboards for:
   - Request count
   - Error rates
   - Response times
   - Disk usage
   - Memory usage

### Application Logs

```bash
# View application logs
tail -f /var/log/gunicorn/error.log
tail -f /var/log/gunicorn/access.log

# View systemd logs
journalctl -u movie_magic -f
journalctl -u movie_magic -n 100

# View Nginx logs
tail -f /var/log/nginx/error.log
tail -f /var/log/nginx/access.log
```

### Health Check

```bash
# Test application endpoint
curl http://your-ec2-ip/
curl http://your-ec2-ip/health

# Test specific routes
curl http://your-ec2-ip/auth/login
curl http://your-ec2-ip/movies/browse
```

## Troubleshooting

### Application Not Starting

```bash
# Check service status
sudo systemctl status movie_magic

# View error logs
sudo journalctl -u movie_magic -e

# Check Python logs
tail -f logs/movie_magic.log

# Verify virtual environment
ls -la venv/bin/python
```

### DynamoDB Connection Issues

```bash
# Verify AWS credentials
aws sts get-caller-identity

# Test DynamoDB access
aws dynamodb list-tables --region us-east-1

# Check security group allows outbound
aws ec2 describe-security-groups --group-ids sg-xxxxx
```

### Nginx Not Working

```bash
# Check Nginx syntax
sudo nginx -t

# Check Nginx logs
sudo tail -f /var/log/nginx/error.log

# Restart Nginx
sudo systemctl restart nginx

# Check if port 80 is in use
sudo lsof -i :80
```

### High CPU/Memory Usage

```bash
# Check running processes
top -b -n 1

# Check Gunicorn workers
ps aux | grep gunicorn

# Check memory usage
free -h

# Restart application
sudo systemctl restart movie_magic
```

### Permission Denied Errors

```bash
# Fix ownership
sudo chown -R ubuntu:ubuntu /home/ubuntu/movie_magic
sudo chown -R ubuntu:ubuntu /var/log/gunicorn

# Fix permissions
chmod 755 /home/ubuntu/movie_magic
chmod 755 deployment/setup_ec2.sh
```

## Maintenance

### Regular Tasks

- Monitor CloudWatch metrics daily
- Check application logs for errors
- Update system packages
- Test backup/restore procedures
- Monitor DynamoDB usage

### Backup Strategy

```bash
# Export DynamoDB data
aws dynamodb scan \
  --table-name MovieMagic_Bookings \
  --output json > bookings_backup.json

# Backup with AWS Backup service (recommended)
```

### Version Updates

```bash
# Update dependencies
cd /home/ubuntu/movie_magic
source venv/bin/activate
pip install --upgrade -r requirements.txt

# Restart application
sudo systemctl restart movie_magic
```

---

**Need Help?** Check logs and verify all prerequisites are met.
