# Movie Magic Development Guide

## Setting Up Development Environment

### Prerequisites

- Python 3.11+
- Git
- Virtual environment (venv)
- Docker (optional, for local DynamoDB)

### Initial Setup

```bash
# 1. Clone repository
git clone <repository-url>
cd movie_magic

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows

# 4. Install dependencies
pip install -r requirements.txt

# 5. Setup environment file
cp .env.example .env

# 6. Optional: Setup pre-commit hooks
pip install pre-commit
pre-commit install
```

## Running Locally

### Option 1: Development Server

```bash
# Activate virtual environment
source venv/bin/activate

# Set environment
export FLASK_ENV=development
export FLASK_APP=main.py

# Run server
python main.py

# Server runs at http://localhost:5000
```

### Option 2: With Docker

```bash
# Start all services
docker-compose up --build

# Access at:
# Flask app: http://localhost:5000
# Nginx: http://localhost:8080
# DynamoDB UI: http://localhost:8001
```

## Database Setup

### Using Docker DynamoDB Local

```bash
# Start DynamoDB
docker-compose up -d dynamodb

# Initialize tables
python main.py init-db

# Seed data
python main.py seed-data
```

### Using AWS DynamoDB

Update `.env`:
```
USE_LOCAL_DYNAMODB=false
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
```

Then run:
```bash
python main.py init-db
python main.py seed-data
```

## Project Structure

```
movie_magic/
├── app/                    # Application package
│   ├── __init__.py        # App factory
│   ├── config.py          # Configuration
│   ├── models.py          # Database models
│   ├── aws_services.py    # AWS integration
│   ├── routes/            # API routes
│   ├── templates/         # HTML templates
│   └── static/            # CSS, JS, images
├── deployment/            # Deployment scripts
├── logs/                  # Application logs
├── main.py               # Entry point
├── requirements.txt      # Dependencies
├── .env.example          # Environment template
└── README.md            # Documentation
```

## Common Development Tasks

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest

# Run with coverage
pytest --cov=app
```

### Create New Route

1. Create file in `app/routes/`
2. Define Flask blueprint
3. Register in `app/__init__.py`

Example:
```python
# app/routes/new_route.py
from flask import Blueprint

new_bp = Blueprint('new', __name__)

@new_bp.route('/example')
def example():
    return 'Example route'
```

Register in `app/__init__.py`:
```python
from app.routes.new_route import new_bp
app.register_blueprint(new_bp)
```

### Add New Template

1. Create `.html` file in `app/templates/`
2. Inherit from `base.html`
3. Use Jinja2 syntax

Example:
```html
{% extends "base.html" %}

{% block title %}Page Title{% endblock %}

{% block content %}
<div class="container">
    <!-- Your content -->
</div>
{% endblock %}
```

### Add CSS/JavaScript

- Add to `app/static/css/` or `app/static/js/`
- Include in templates using `{{ url_for() }}`

```html
<link rel="stylesheet" href="{{ url_for('static', filename='css/custom.css') }}">
```

## Code Style Guidelines

### Python

- Follow PEP 8
- Use 4-space indentation
- Use type hints where applicable
- Document functions with docstrings

```python
def get_user_by_email(email: str) -> Optional[Dict]:
    """
    Retrieve user by email address.
    
    Args:
        email: User's email address
        
    Returns:
        Dictionary with user data or None if not found
    """
    pass
```

### HTML/CSS

- Use semantic HTML5 elements
- Follow CSS naming conventions (kebab-case)
- Use CSS variables for colors and spacing

### JavaScript

- Use modern ES6+ features
- Add comments for complex logic
- Use meaningful variable names

## Debugging

### Debug Mode

```python
# In development, Flask debug mode is enabled
# Changes auto-reload the server
from flask import current_app
current_app.logger.debug("Debug message")
```

### Using Python Debugger

```python
# Add breakpoint in code
breakpoint()

# Or use pdb
import pdb; pdb.set_trace()
```

### Viewing Logs

```bash
# Flask logs
tail -f logs/movie_magic.log

# DynamoDB operations
docker-compose logs dynamodb
```

## Performance Tips

1. **Database**: Use proper indexes
2. **Caching**: Implement Redis for session/data caching
3. **Frontend**: Minify CSS/JS in production
4. **Images**: Compress poster images
5. **API**: Implement pagination

## Security Checklist

- [ ] Change SECRET_KEY in production
- [ ] Use HTTPS
- [ ] Enable CSRF protection
- [ ] Validate all inputs
- [ ] Use parameterized queries
- [ ] Hash passwords properly
- [ ] Restrict database permissions
- [ ] Keep dependencies updated

## Deployment Checklist

Before deploying to production:

- [ ] Update SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Configure AWS credentials
- [ ] Set up DynamoDB tables
- [ ] Configure SNS topic
- [ ] Enable HTTPS
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Test all user flows
- [ ] Load testing

## Troubleshooting

### Import Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Check Python path
python -c "import sys; print(sys.path)"
```

### Database Connection Issues

```bash
# Check DynamoDB
docker-compose logs dynamodb

# Test connection
python -c "from app.models import init_dynamodb; init_dynamodb()"
```

### Port Already in Use

```bash
# Find process on port
lsof -i :5000

# Kill process
kill -9 <PID>
```

## Contributing

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test
3. Commit: `git commit -m "Add your feature"`
4. Push: `git push origin feature/your-feature`
5. Create Pull Request

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [AWS SDK for Python](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [DynamoDB Documentation](https://docs.aws.amazon.com/dynamodb/)
- [Python Style Guide (PEP 8)](https://www.python.org/dev/peps/pep-0008/)

## Getting Help

- Check existing issues
- Review documentation
- Ask in team chat
- Email support team

---

**Happy Coding!** 🚀
