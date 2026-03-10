#!/bin/bash

# Make scripts executable
chmod +x deployment/setup_ec2.sh
chmod +x deployment/install_dependencies.sh
chmod +x deployment/start_app.sh

echo "✓ Scripts made executable"
echo ""
echo "Movie Magic - Setup Complete!"
echo ""
echo "Next steps:"
echo ""
echo "1. Local Development:"
echo "   python3 -m venv venv"
echo "   source venv/bin/activate"
echo "   pip install -r requirements.txt"
echo "   cp .env.example .env"
echo "   python main.py"
echo ""
echo "2. Docker Deployment:"
echo "   docker-compose up --build"
echo ""
echo "3. AWS EC2 Deployment:"
echo "   - Create EC2 instance (Ubuntu 20.04)"
echo "   - Copy deployment/setup_ec2.sh to instance"
echo "   - Run: bash deployment/setup_ec2.sh"
echo "   - Update .env with AWS credentials"
echo "   - Access at: http://your-ec2-ip"
echo ""
echo "For more information, see:"
echo "  - README.md (Overview)"
echo "  - DEPLOYMENT.md (Deployment guide)"
echo "  - DEVELOPMENT.md (Development guide)"
echo "  - API.md (API documentation)"
echo ""
