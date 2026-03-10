# Movie Magic - Smart Movie Ticket Booking Application

A full-stack cloud-based movie ticket booking system built with Flask, AWS, and modern web technologies.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-green)
![License](https://img.shields.io/badge/license-MIT-blue)

## 🎬 Overview

Movie Magic is a comprehensive hands-on project that teaches cloud development and deployment through building a practical ticket booking application. The system demonstrates modern web development practices, cloud architecture, and production deployment strategies.

### Key Features

- **User Management**: Registration, login, and profile management
- **Movie Browsing**: Search and filter movies by genre, rating, and location
- **Interactive Seat Selection**: Real-time seat availability and selection
- **Secure Booking**: Complete booking workflow with payment integration
- **Email Notifications**: Automated booking confirmations via AWS SNS
- **Booking History**: Track all user bookings with easy retrieval
- **Multi-Theater Support**: Browse movies across multiple theater locations
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## 🏗️ Architecture

### Technology Stack

```
Frontend:
  - HTML5, CSS3, JavaScript
  - Responsive design with modern CSS Grid/Flexbox
  
Backend:
  - Flask (Python web framework)
  - Flask-CORS for cross-origin requests
  
Cloud Services:
  - AWS EC2: Application hosting
  - AWS DynamoDB: NoSQL database for scalability
  - AWS SNS: Email notifications
  - AWS CloudWatch: Logging and monitoring
  
Deployment:
  - Gunicorn: Python WSGI server
  - Nginx: Reverse proxy
  - Docker: Containerization
  - systemd: Process management
```

### System Architecture

```
┌─────────────────────────────────────────────┐
│              Frontend (Browser)             │
│         HTML/CSS/JavaScript UI              │
└────────────────────┬────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────┐
│          Nginx Reverse Proxy                │
│      - Load balancing                       │
│      - Static file serving                  │
│      - SSL/TLS termination                  │
└────────────────────┬────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────┐
│          Gunicorn WSGI Server              │
│      - Multiple worker processes            │
│      - Request handling                     │
└────────────────────┬────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────┐
│        Flask Application (main.py)          │
│  - Authentication routes                    │
│  - Movie browsing routes                    │
│  - Bookings management                      │
│  - API endpoints                            │
└────────────────────┬────────────────────────┘
                     │
   ┌─────────────────┼─────────────────┐
   │                 │                 │
   ▼                 ▼                 ▼
┌─────────┐  ┌──────────────┐  ┌────────────┐
│DynamoDB │  │ AWS SNS      │  │CloudWatch  │
│ Users   │  │Notifications │  │   Logs     │
│ Movies  │  │ & Emails     │  │ Metrics    │
│Bookings │  │              │  │            │
└─────────┘  └──────────────┘  └────────────┘
```

## 📋 Prerequisites

### For Local Development

- Python 3.11+
- pip (Python package manager)
- Virtual environment (venv)
- Git

### For AWS Deployment

- AWS Account with appropriate permissions
- EC2 instance (Ubuntu 20.04 recommended)
- DynamoDB enabled
- SNS topic configured
- AWS CLI configured with credentials

### For Docker Deployment

- Docker installed
- Docker Compose installed

## 🚀 Quick Start

### 1. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/your-repo/movie_magic.git
cd movie_magic

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your settings
nano .env
```

Configure the following:
```
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
SNS_TOPIC_ARN=your-sns-topic-arn
```

### 3. Initialize Database

```bash
# For local development with DynamoDB Local
docker-compose up -d dynamodb

# Initialize tables
python main.py init-db

# Seed sample data
python main.py seed-data
```

### 4. Run Application

```bash
# Development server
python main.py

# Server starts at http://localhost:5000
```

## 📦 Docker Deployment

### Run with Docker Compose

```bash
# Build and start all services
docker-compose up --build

# Access the application
# http://localhost:8080

# Stop services
docker-compose down
```

This includes:
- Flask application
- DynamoDB Local
- Redis cache
- Nginx reverse proxy

## ☁️ AWS EC2 Deployment

### Automated Setup

```bash
# SSH into EC2 instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# Run setup script
bash deployment/setup_ec2.sh

# Update environment variables
nano .env
```

### Manual Deployment Steps

1. **Connect to EC2**
```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

2. **Install Dependencies**
```bash
bash deployment/install_dependencies.sh
```

3. **Configure Environment**
```bash
cp .env.example .env
nano .env  # Edit with AWS credentials
```

4. **Start Application**
```bash
# Using systemd
sudo systemctl start movie_magic
sudo systemctl status movie_magic

# View logs
sudo journalctl -u movie_magic -f
```

5. **Configure Security Groups**
   - Allow HTTP (80)
   - Allow HTTPS (443)
   - Restrict other ports to your IP

## 📂 Project Structure

```
movie_magic/
├── app/                          # Application package
│   ├── __init__.py              # Flask app factory
│   ├── config.py                # Configuration management
│   ├── models.py                # DynamoDB models
│   ├── aws_services.py          # AWS SNS integration
│   ├── routes/                  # Route blueprints
│   │   ├── main.py             # Main routes
│   │   ├── auth.py             # Authentication routes
│   │   ├── movies.py           # Movie routes
│   │   └── bookings.py         # Booking routes
│   ├── templates/               # HTML templates
│   │   ├── base.html           # Base template
│   │   ├── index.html          # Homepage
│   │   ├── register.html       # Registration page
│   │   ├── login.html          # Login page
│   │   ├── movies.html         # Movie listing
│   │   ├── movie_details.html  # Movie details
│   │   ├── booking.html        # Seat selection
│   │   ├── confirmation.html   # Booking confirmation
│   │   ├── booking_history.html # User bookings
│   │   ├── dashboard.html      # User dashboard
│   │   ├── profile.html        # User profile
│   │   ├── about.html          # About page
│   │   ├── contact.html        # Contact page
│   │   └── error.html          # Error page
│   └── static/                  # Static files
│       ├── css/
│       │   └── style.css       # Main stylesheet
│       └── js/
│           └── script.js       # JavaScript functionality
├── deployment/                  # Deployment scripts
│   ├── setup_ec2.sh           # EC2 setup
│   ├── install_dependencies.sh # Dependency installation
│   └── start_app.sh           # Application startup
├── main.py                      # Application entry point
├── requirements.txt             # Python dependencies
├── .env.example               # Environment template
├── gunicorn_config.py         # Gunicorn configuration
├── nginx.conf                 # Nginx configuration
├── docker-compose.yml         # Docker compose config
├── Dockerfile                 # Docker image config
└── README.md                  # This file
```

## 🗄️ Database Schema

### DynamoDB Tables

#### Users Table
```
UserID (PK)      : String
Email (SK)       : String
Username         : String
PasswordHash     : String
FullName         : String
CreatedAt        : String (ISO timestamp)
UpdatedAt        : String (ISO timestamp)
Phone            : String
Address          : String
City             : String
State            : String
ZipCode          : String
Bookings         : List
```

#### Movies Table
```
MovieID (PK)     : String
Title            : String
Description      : String
Genre            : String
Duration         : Number
Rating           : String
ReleaseDate      : String
PosterURL        : String
CreatedAt        : String
IsActive         : Boolean
```

#### Theaters Table
```
TheaterID (PK)   : String
Name             : String
City             : String
State            : String
Capacity         : Number
CreatedAt        : String
IsActive         : Boolean
```

#### Bookings Table
```
BookingID (PK)   : String
UserID (SK)      : String
MovieID          : String
TheaterID        : String
ShowTime         : String
Seats            : List
TotalPrice       : Number
Status           : String (CONFIRMED, CANCELLED)
CreatedAt        : String
UpdatedAt        : String
```

## 🔐 Security Features

- Password hashing with SHA-256
- Session management with secure cookies
- CORS protection
- SQL injection prevention (ORM usage)
- HTTPS/TLS support
- Environment variable configuration
- AWS IAM role-based access control

## 📨 Email Notifications

Booking confirmations are sent via AWS SNS with:
- Booking details
- Movie/Theater information
- Seat assignments
- Total amount paid
- User-friendly formatting

## 🧪 Testing

```bash
# Run tests (if test suite exists)
pytest tests/

# Test with coverage
pytest --cov=app tests/
```

### Manual Testing Workflow

1. **Registration**: Create new user account
2. **Login**: Authenticate with credentials
3. **Browse**: Search and filter movies
4. **Select Seats**: Choose preferred seats
5. **Confirm**: Complete booking
6. **History**: View booking records
7. **Email**: Check for confirmation email

## 📊 Monitoring and Logs

### CloudWatch

Access logs and metrics via AWS CloudWatch:
- Application logs
- System metrics
- Error tracking
- Performance monitoring

### Local Logging

```bash
# View application logs
tail -f logs/movie_magic.log

# View Gunicorn logs
sudo journalctl -u movie_magic -f

# View Nginx logs
sudo tail -f /var/log/nginx/error.log
```

## 🚀 Performance Optimization

### Implemented

- Database indexing on commonly queried fields
- Caching strategies (Redis optional)
- Gzip compression for static files
- Lazy loading for images
- Minified CSS/JavaScript
- Database connection pooling

### Recommendations

- Implement Redis cache layer
- Add CDN for static assets
- Use database read replicas
- Implement API rate limiting
- Add load balancing for multiple instances

## 🐛 Troubleshooting

### Application Won't Start

```bash
# Check Python version
python --version  # Should be 3.11+

# Verify dependencies
pip list

# Check Flask app
python -c "from app import create_app; create_app()"
```

### DynamoDB Connection Error

```bash
# Verify AWS credentials
aws sts get-caller-identity

# Check DynamoDB availability
aws dynamodb list-tables

# For local testing
docker-compose up dynamodb
```

### SNS Not Sending Emails

```bash
# Verify SNS topic exists
aws sns list-topics

# Check SNS subscription confirmations
# Visit Amazon SNS console and confirm email subscriptions
```

### Nginx Issues

```bash
# Test Nginx configuration
sudo nginx -t

# Reload Nginx
sudo systemctl reload nginx

# Check status
sudo systemctl status nginx
```

## 📈 Scaling Strategies

### Horizontal Scaling

1. Use AWS Auto Scaling Groups
2. Load Balancer (ALB/NLB)
3. Multiple EC2 instances running Gunicorn

### Vertical Scaling

1. Increase EC2 instance size
2. Optimize Gunicorn worker count
3. Database performance tuning

### Database Scaling

1. DynamoDB auto-scaling
2. Read and write capacity units adjustment
3. Implement caching layer
4. Database replication

## 📚 Learning Resources

### Concepts Covered

- Flask web framework fundamentals
- AWS services (EC2, DynamoDB, SNS, CloudWatch)
- RESTful API design
- Database design and optimization
- Authentication and security
- Deployment and DevOps practices
- Cloud architecture patterns
- Performance monitoring

### Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [AWS Documentation](https://docs.aws.amazon.com/)
- [DynamoDB Best Practices](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [Gunicorn Documentation](https://gunicorn.org/)

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🎯 Project Outcomes

After completing this project, you will understand:

✅ Full-stack web application development
✅ AWS cloud services integration
✅ Database design with DynamoDB
✅ Web security best practices
✅ Application deployment and monitoring
✅ Scalable architecture design
✅ Email notification systems
✅ Performance optimization
✅ Infrastructure as Code
✅ DevOps practices

## 🆘 Support

For issues, questions, or suggestions:

- 📧 Email: support@moviemagic.com
- 💬 GitHub Issues: [Submit Issue]
- 📖 Documentation: [Wiki]

---

**Built with ❤️ for Cloud Developers**

*Movie Magic - Your gateway to the cloud!* 🎬☁️
