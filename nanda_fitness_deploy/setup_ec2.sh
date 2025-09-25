#!/bin/bash

echo "🚀 NANDA Fitness Coach Agent - EC2 Setup Script"
echo "=============================================="

# Check if ANTHROPIC_API_KEY is provided as argument
if [ -z "$1" ]; then
    echo "❌ Please provide your Anthropic API key as an argument"
    echo "Usage: ./setup_ec2.sh YOUR_ANTHROPIC_API_KEY"
    exit 1
fi

ANTHROPIC_API_KEY="$1"
DOMAIN="agenticcoach.health"

echo "📦 Installing system dependencies..."
sudo dnf update -y || sudo apt update -y
sudo dnf install -y python3.11 python3.11-pip python3.11-devel git certbot || \
    sudo apt install -y python3.11 python3-pip python3.11-dev git certbot

echo "🐍 Setting up Python environment..."
python3.11 -m venv venv || python3 -m venv venv
source venv/bin/activate

echo "📚 Installing Python packages..."
pip install --upgrade pip
pip install -r requirements.txt

# Try to install MCP (optional, may fail)
pip install mcp 2>/dev/null || echo "MCP not available, continuing..."

echo "🔒 Setting up SSL certificates..."
sudo certbot certonly --standalone -d $DOMAIN \
    --non-interactive --agree-tos --email frankwei312@gmail.com

# Copy certificates to current directory
sudo cp -L /etc/letsencrypt/live/$DOMAIN/fullchain.pem . 2>/dev/null || echo "SSL cert copy failed, will retry"
sudo cp -L /etc/letsencrypt/live/$DOMAIN/privkey.pem . 2>/dev/null || echo "SSL key copy failed, will retry"
sudo chown $USER:$USER *.pem 2>/dev/null || echo "Ownership change failed"
chmod 600 *.pem 2>/dev/null || echo "Permission change failed"

echo "📝 Creating environment file..."
cat > .env << EOF
ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY
DOMAIN_NAME=$DOMAIN
PYTHONPATH=/home/\$USER/nanda_fitness_deploy/adapter-main:\$PYTHONPATH
EOF

echo "🔧 Creating systemd service..."
sudo tee /etc/systemd/system/nanda-fitness.service > /dev/null << EOF
[Unit]
Description=NANDA Fitness Coach Agent
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=/home/$USER/nanda_fitness_deploy
Environment="PATH=/home/$USER/nanda_fitness_deploy/venv/bin:/usr/local/bin:/usr/bin:/bin"
Environment="PYTHONPATH=/home/$USER/nanda_fitness_deploy/adapter-main"
EnvironmentFile=/home/$USER/nanda_fitness_deploy/.env
ExecStart=/home/$USER/nanda_fitness_deploy/venv/bin/python nanda_fitness_coach.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

echo "🚀 Starting the service..."
sudo systemctl daemon-reload
sudo systemctl enable nanda-fitness.service
sudo systemctl start nanda-fitness.service

echo ""
echo "✅ Setup complete!"
echo ""
echo "📊 Check service status:"
echo "   sudo systemctl status nanda-fitness.service"
echo ""
echo "📜 View logs (enrollment link will appear here):"
echo "   sudo journalctl -u nanda-fitness.service -f"
echo ""
echo "🔄 Restart service if needed:"
echo "   sudo systemctl restart nanda-fitness.service"
echo ""
echo "The enrollment link format will be:"
echo "https://chat.nanda-registry.com/landing.html?agentId=YOUR_AGENT_ID"