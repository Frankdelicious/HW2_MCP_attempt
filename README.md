# MIT AI Studio - NANDA Fitness Coach Agent

## Project Overview
This project integrates a CrewAI-powered fitness coaching application with the NANDA Adapter SDK to make it persistent, discoverable, and interoperable on the Agentic Web. The fitness coach provides personalized workout and nutrition plans using Anthropic's Claude API.

## Architecture
- **Multi-Agent System**: Uses CrewAI with specialized agents for fitness analysis, workout planning, and nutrition guidance
- **NANDA Integration**: Deployed using NANDA Adapter SDK for agent-to-agent communication
- **API**: Anthropic Claude (claude-3-haiku) for intelligent responses
- **Deployment**: AWS EC2 with SSL/TLS domain configuration

## Core Components
1. **Health Data Model** (`health_data_model.py`): Comprehensive health metrics tracking
2. **Fitness Coach App** (`fitness_coach_app.py`): Main CrewAI application with specialized agents
3. **NANDA Integration** (`nanda_fitness_coach.py`): NANDA adapter wrapper for the fitness coach
4. **Deployment Script** (`deploy_nanda_on_ec2.sh`): Automated EC2 deployment

## Installation

### Prerequisites
- AWS EC2 instance (Ubuntu/Amazon Linux)
- Domain name with DNS configured
- Anthropic API key
- Python 3.11+

### Quick Start
```bash
# Clone repository
git clone [your-repo-url]
cd nanda-fitness-coach

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export ANTHROPIC_API_KEY="your-api-key"
export DOMAIN_NAME="your-domain.com"

# Run NANDA agent
python nanda_fitness_coach.py
```

### EC2 Deployment
```bash
# Use the deployment script
chmod +x deploy_nanda_on_ec2.sh
./deploy_nanda_on_ec2.sh YOUR_ANTHROPIC_API_KEY
```

## Features
- **Personalized Workout Plans**: Based on fitness level, goals, and recovery status
- **Nutrition Guidance**: Customized meal plans and dietary recommendations
- **Health Metrics Analysis**: Interprets data from wearables and health devices
- **Recovery Optimization**: Sleep and recovery recommendations
- **NANDA Network Integration**: Discoverable and interoperable with other agents

## Agent Capabilities
The fitness coach agent specializes in:
- Analyzing comprehensive health data (heart rate, HRV, VO2 max, sleep patterns)
- Generating personalized workout plans with specific exercises and progressions
- Creating nutrition plans with meal recommendations and caloric targets
- Providing recovery and sleep optimization advice
- Adapting recommendations based on fitness level and goals

## Technology Stack
- **AI Framework**: CrewAI + LangChain
- **Language Model**: Anthropic Claude 3 Haiku
- **Agent Network**: NANDA Adapter SDK
- **Deployment**: AWS EC2 + Let's Encrypt SSL
- **Runtime**: Python 3.11

## Project Structure
```
.
├── health_data_model.py       # Health metrics data structures
├── fitness_coach_app.py       # CrewAI fitness coach implementation
├── nanda_fitness_coach.py     # NANDA adapter integration
├── requirements.txt           # Python dependencies
├── deploy_nanda_on_ec2.sh    # Deployment automation script
└── nanda_fitness_deploy/      # NANDA deployment package
    └── adapter-main/          # NANDA Adapter SDK
```

## What This Agent Does
This fitness coach agent provides personalized health and fitness guidance through the NANDA network. When users interact with the agent, it:
1. Analyzes their fitness-related questions or health data
2. Leverages CrewAI's multi-agent system for comprehensive analysis
3. Generates actionable, personalized recommendations
4. Delivers responses through the NANDA chat interface

The agent is designed to be a knowledgeable, encouraging fitness companion that helps users achieve their health goals through evidence-based advice and personalized planning.

## Feedback on NANDA Adapter
The NANDA Adapter SDK successfully enables agent interoperability on the Agentic Web. Key observations:
- **Strengths**: Simple integration API, robust agent discovery, SSL support
- **Challenges**: DNS propagation time for new domains, initial setup complexity
- **Opportunity**: Potential for rich agent-to-agent fitness ecosystem

## Author
MIT AI Studio Student Project - Demonstrating CrewAI integration with NANDA for the Agentic Web

## License
MIT License