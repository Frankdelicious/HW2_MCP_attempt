#!/bin/bash

echo "🚀 NANDA Fitness Coach Agent - EC2 Deployment Script"
echo "=================================================="

# Check if ANTHROPIC_API_KEY is provided
if [ -z "$1" ]; then
    echo "❌ Please provide your Anthropic API key as an argument"
    echo "Usage: ./deploy_ec2.sh YOUR_ANTHROPIC_API_KEY"
    exit 1
fi

ANTHROPIC_API_KEY="$1"
DOMAIN="${2:-localhost}"

echo "📦 Installing system dependencies..."
sudo dnf update -y || sudo apt update -y
sudo dnf install -y python3.11 python3.11-pip git certbot || \
    sudo apt install -y python3.11 python3-pip git certbot

echo "🐍 Setting up Python environment..."
python3.11 -m venv venv || python3 -m venv venv
source venv/bin/activate

echo "📚 Installing Python packages..."
pip install --upgrade pip
pip install -r requirements.txt

# Install NANDA adapter from source
if [ -d "nanda_fitness_deploy/adapter-main" ]; then
    echo "📦 Installing NANDA Adapter SDK..."
    pip install -e ./nanda_fitness_deploy/adapter-main
fi

# SSL setup if domain is provided
if [ "$DOMAIN" != "localhost" ]; then
    echo "🔒 Setting up SSL certificates for $DOMAIN..."
    sudo certbot certonly --standalone -d $DOMAIN \
        --non-interactive --agree-tos --email admin@$DOMAIN
    
    # Copy certificates
    sudo cp -L /etc/letsencrypt/live/$DOMAIN/fullchain.pem . 2>/dev/null
    sudo cp -L /etc/letsencrypt/live/$DOMAIN/privkey.pem . 2>/dev/null
    sudo chown $USER:$USER *.pem 2>/dev/null
    chmod 600 *.pem 2>/dev/null
fi

echo "📝 Creating environment file..."
cat > .env << EOF
ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY
DOMAIN_NAME=$DOMAIN
EOF

echo "🚀 Starting NANDA Fitness Coach Agent..."
if [ "$DOMAIN" != "localhost" ]; then
    echo "Running in PRODUCTION mode with SSL..."
    nohup python nanda_fitness_coach.py > nanda.log 2>&1 &
else
    echo "Running in DEVELOPMENT mode..."
    python nanda_fitness_coach.py
fi

echo ""
echo "✅ Deployment complete!"
echo ""
echo "📊 Check logs:"
echo "   tail -f nanda.log"
echo ""
echo "📱 Get enrollment link from logs:"
echo "   grep 'enrollment' nanda.log"