# MIT AI Studio - NANDA Fitness Coach Agent

## Overview

This project is a comprehensive AI-powered fitness coaching system that integrates CrewAI multi-agent capabilities with the NANDA Adapter SDK. The system processes comprehensive health data from wearable devices and provides personalized fitness and nutrition recommendations through intelligent agent-to-agent communication on the Agentic Web. The fitness coach analyzes complex health metrics including cardiovascular data, sleep patterns, activity levels, and recovery indicators to create tailored workout plans and nutrition guidance.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Multi-Agent Framework
The system employs CrewAI as its core multi-agent orchestration framework, featuring specialized agents with distinct roles and responsibilities:

- **Health Data Analyst Agent**: Processes comprehensive health metrics from wearable devices including heart rate variability, sleep stages, VO2 max, body composition, and recovery indicators
- **Personal Fitness Coach Agent**: Creates personalized workout and nutrition plans based on analyzed health data
- **Research Assistant Agent**: Provides fitness status insights, recovery analysis, and health trend identification

### NANDA Integration Layer
The NANDA Adapter SDK wraps the CrewAI system to enable persistent, discoverable, and interoperable agent communication:

- **Agent Bridge**: Handles message routing and protocol translation between agents
- **Registry Integration**: Automatic agent discovery via MIT NANDA Index
- **SSL/TLS Support**: Production-ready deployment with Let's Encrypt certificates
- **Multi-protocol Communication**: Universal agent-to-agent communication capabilities

### Health Data Model
A comprehensive data structure captures all metrics from modern wearables and health applications:

- **Cardiovascular Metrics**: Heart rate, blood pressure, VO2 max, HRV
- **Activity Tracking**: Steps, distance, calories, active minutes, floors climbed
- **Sleep Analysis**: Total duration, sleep stages (deep, REM, light), efficiency scores
- **Body Composition**: Weight, height, BMI, body fat percentage, muscle mass
- **Recovery Indicators**: Stress levels, energy scores, readiness metrics
- **Environmental Data**: Temperature, humidity, altitude tracking
- **Workout Metrics**: Exercise types, duration, intensity, performance data
- **Nutrition Tracking**: Caloric intake, macronutrients, hydration levels

### AI Language Model Integration
The system utilizes Anthropic's Claude (claude-3-haiku) as the primary language model for intelligent responses and analysis. This choice ensures reliable performance while maintaining cost efficiency for multi-agent interactions.

### Deployment Architecture
Production deployment is designed for AWS EC2 with automated SSL/TLS configuration:

- **Server Infrastructure**: Ubuntu/Amazon Linux EC2 instances
- **Domain Management**: Custom domain configuration with DNS setup
- **Certificate Management**: Automated Let's Encrypt SSL certificate provisioning
- **Process Management**: Background service deployment with logging

## External Dependencies

### AI and ML Services
- **Anthropic Claude API**: Primary language model for agent intelligence (claude-3-haiku-20240307)
- **CrewAI Framework**: Multi-agent orchestration and task management
- **LangChain**: Language model integration and chain operations

### Communication Protocols
- **NANDA Adapter SDK**: Agent-to-agent communication framework
- **python-a2a**: Low-level agent communication protocol
- **Flask**: Web framework for HTTP endpoints and UI interfaces
- **Flask-CORS**: Cross-origin resource sharing for web interfaces

### Data Processing and Storage
- **Pandas**: Health data manipulation and analysis
- **Pydantic**: Data validation and serialization
- **MongoDB (PyMongo)**: Optional document storage for agent state persistence

### Infrastructure and Deployment
- **AWS EC2**: Cloud compute infrastructure
- **Let's Encrypt**: SSL/TLS certificate provisioning
- **Gunicorn**: WSGI HTTP server for production deployment
- **Python-dotenv**: Environment variable management

### Development and Utilities
- **Requests**: HTTP client for external API communication
- **CrewAI Tools**: Extended toolset for agent capabilities including file operations
- **FileWriterTool**: Enables agents to generate and save workout plans and reports