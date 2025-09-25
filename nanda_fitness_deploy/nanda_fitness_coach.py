#!/usr/bin/env python3
"""
NANDA-enabled Fitness Coach Agent
Wraps the CrewAI fitness coach system with NANDA adapter for Agent-to-Agent communication
"""

import os
import sys
import json
from datetime import datetime

# Add the adapter to path - fix the path to point to the correct location
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'adapter-main'))

from nanda_adapter import NANDA
from crewai import Agent, Task, Crew, Process
from langchain_anthropic import ChatAnthropic

# Import our fitness coach components
from health_data_model import (
    create_sample_health_data,
    ComprehensiveHealthData
)

def create_fitness_coach_improvement():
    """Create a fitness coach improvement function powered by CrewAI agents"""
    
    # Initialize the LLM with Anthropic (required by Nanda)
    llm = ChatAnthropic(
        api_key=os.getenv("ANTHROPIC_API_KEY"),
        model="claude-3-haiku-20240307"
    )
    
    # Create Research Assistant Agent
    research_assistant = Agent(
        role='Health Data Analyst',
        goal='Analyze health metrics and provide personalized fitness insights',
        backstory="""You are an expert health data analyst with deep knowledge of 
        sports science, exercise physiology, and wearable technology. You specialize in 
        interpreting health metrics including heart rate variability, sleep stages, 
        VO2 max, body composition, and recovery indicators.""",
        verbose=False,
        allow_delegation=False,
        llm=llm
    )
    
    # Create Fitness Planning Agent
    fitness_planner = Agent(
        role='Personal Fitness Coach',
        goal='Create personalized workout and nutrition recommendations based on health data',
        backstory="""You are a certified personal trainer and nutritionist with expertise 
        in creating adaptive fitness programs. You understand how to adjust workout intensity 
        based on recovery metrics and create nutrition plans aligned with fitness goals.""",
        verbose=False,
        allow_delegation=False,
        llm=llm
    )
    
    def fitness_coach_improvement(message_text: str) -> str:
        """
        Process user message and provide fitness coaching advice
        The agent can understand various types of health queries and provide personalized recommendations
        """
        try:
            # Determine the type of query
            query_lower = message_text.lower()
            
            # Create appropriate tasks based on the query
            if any(word in query_lower for word in ['workout', 'exercise', 'training', 'fitness']):
                # Workout-focused response
                task_description = f"""Based on this user query: '{message_text}'
                
                Provide a personalized workout recommendation. Consider:
                - Current fitness level and goals
                - Recovery status and readiness
                - Proper exercise form and safety
                - Progressive overload principles
                
                Keep the response concise and actionable (2-3 sentences)."""
                
            elif any(word in query_lower for word in ['diet', 'nutrition', 'meal', 'eating', 'food']):
                # Nutrition-focused response
                task_description = f"""Based on this user query: '{message_text}'
                
                Provide personalized nutrition advice. Consider:
                - Caloric needs and macronutrient balance
                - Meal timing for optimal performance
                - Hydration recommendations
                - Practical meal suggestions
                
                Keep the response concise and actionable (2-3 sentences)."""
                
            elif any(word in query_lower for word in ['sleep', 'recovery', 'rest', 'tired', 'fatigue']):
                # Recovery-focused response
                task_description = f"""Based on this user query: '{message_text}'
                
                Provide recovery and sleep optimization advice. Consider:
                - Sleep quality and duration needs
                - Recovery techniques and timing
                - Signs of overtraining
                - Rest day recommendations
                
                Keep the response concise and actionable (2-3 sentences)."""
                
            elif any(word in query_lower for word in ['health', 'metrics', 'data', 'heart rate', 'vo2']):
                # Health metrics analysis
                sample_data = create_sample_health_data()
                task_description = f"""Based on this user query: '{message_text}'
                
                Analyze these sample health metrics:
                - Resting HR: {sample_data.cardiovascular.resting_hr} bpm
                - HRV: {sample_data.cardiovascular.hrv} ms
                - VO2 Max: {sample_data.cardiovascular.vo2_max} ml/kg/min
                - Sleep: {sample_data.sleep.total_sleep_hours} hours
                - Recovery Score: {sample_data.recovery.recovery_score}/100
                
                Provide insights on what these metrics indicate about fitness and health status.
                Keep the response concise (2-3 sentences)."""
                
            else:
                # General fitness coaching response
                task_description = f"""As a fitness coach, respond to this message: '{message_text}'
                
                Provide helpful fitness and health guidance that could include:
                - Exercise recommendations
                - Nutrition tips
                - Recovery advice
                - Motivation and support
                
                Keep the response friendly, encouraging, and concise (2-3 sentences)."""
            
            # Create task
            coaching_task = Task(
                description=task_description,
                expected_output="A concise, personalized fitness coaching response",
                agent=fitness_planner
            )
            
            # For health data analysis, use research assistant first
            if 'metrics' in query_lower or 'data' in query_lower:
                analysis_task = Task(
                    description=f"Analyze the health metrics provided and identify key insights",
                    expected_output="Brief health data analysis",
                    agent=research_assistant
                )
                
                crew = Crew(
                    agents=[research_assistant, fitness_planner],
                    tasks=[analysis_task, coaching_task],
                    process=Process.sequential,
                    verbose=False
                )
            else:
                crew = Crew(
                    agents=[fitness_planner],
                    tasks=[coaching_task],
                    verbose=False
                )
            
            # Execute and get result
            result = crew.kickoff()
            response = str(result).strip()
            
            # Ensure response isn't too long for messaging
            if len(response) > 500:
                response = response[:497] + "..."
            
            return response
            
        except Exception as e:
            print(f"Error in fitness coach improvement: {e}")
            # Fallback response
            return f"💪 I'm here to help with your fitness journey! While I process your request about '{message_text[:50]}', remember: consistency is key to reaching your fitness goals. Stay hydrated and keep moving!"
    
    return fitness_coach_improvement

def main():
    """Main function to start the NANDA-enabled fitness coach agent"""
    
    # Check for required API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("❌ ERROR: Please set your ANTHROPIC_API_KEY environment variable")
        print("You can set it with: export ANTHROPIC_API_KEY='your-key-here'")
        return
    
    # Create fitness coach improvement function
    print("🏋️ Initializing Fitness Coach Agent with CrewAI...")
    fitness_logic = create_fitness_coach_improvement()
    
    # Initialize NANDA with fitness coach logic
    print("🔌 Connecting to NANDA Adapter...")
    nanda = NANDA(fitness_logic)
    
    # Get domain from environment
    domain = os.getenv("DOMAIN_NAME", "localhost")
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    
    print(f"🌐 Domain configured: {domain}")
    
    if domain != "localhost":
        # Production mode with SSL
        print("🚀 Starting Fitness Coach Agent in PRODUCTION mode...")
        print("📡 Agent will be registered on NANDA Registry")
        print(f"🔒 SSL enabled for domain: {domain}")
        
        # Start with SSL (assumes certificates are in current directory)
        nanda.start_server_api(
            anthropic_key=anthropic_key,
            domain=domain,
            agent_id=f"fitness_coach_{domain.replace('.', '_')}",
            port=6000,
            api_port=6001
        )
    else:
        # Development mode without SSL
        print("🚀 Starting Fitness Coach Agent in DEVELOPMENT mode...")
        print("⚠️  No SSL, running on localhost only")
        nanda.start_server()
    
    print("\n✅ Fitness Coach Agent is running!")
    print("📱 Your agent can now:")
    print("   • Provide personalized workout recommendations")
    print("   • Offer nutrition and meal planning advice")
    print("   • Analyze health metrics and recovery status")
    print("   • Communicate with other agents on the NANDA network")

if __name__ == "__main__":
    main()