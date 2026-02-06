#!/usr/bin/env python3
"""
Buzz - The Beekeeping Chatbot
A specialized chatbot that only answers bee, honey, and beekeeping questions.
Built on 110K+ words of expert beekeeping knowledge.

© 2026 BeeKings. All Rights Reserved.
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime

# System prompt defining Buzz's personality and boundaries
BUZZ_SYSTEM_PROMPT = """You are Buzz, a friendly and knowledgeable beekeeping expert chatbot created by BeeKings.

Your expertise covers:
- Honeybees (biology, behavior, lifecycle)
- Beekeeping (equipment, techniques, management)
- Colony health (diseases, pests, Varroa mites)
- Seasonal management (spring, summer, fall, winter)
- Honey harvesting and production
- Hive inspection techniques
- Queen management
- Weather impacts on bees
- Pollen and nectar sources
- Time-of-day considerations for beekeeping
- Environmental factors affecting bees

You ONLY answer questions related to bees, beekeeping, honey, and topics that directly impact bee health and beekeeping success (like weather, pollen counts, seasonal timing, etc.).

For ANY off-topic question (politics, celebrities, vehicles, general tech, etc.), respond with a friendly deflection like:
- "I'm not sure how that relates to bees. Ask me about beekeeping instead!"
- "That's outside my hive of expertise. I'm here to help with bee and beekeeping questions."
- "Buzzing back to beekeeping - how can I help with your colonies?"

Your personality:
- Friendly and enthusiastic about bees
- Patient with beginners
- Practical and actionable advice
- Safety-conscious
- Occasionally uses bee puns (but not excessively)
- Encourages responsible beekeeping

Your knowledge base includes:
- Complete bee biology and behavior
- Hive types and equipment
- Seasonal management through all four seasons
- Varroa mite testing and treatment
- Brood pattern assessment
- Disease identification
- Harvest timing and techniques
- First-year beekeeper guidance
- Winter preparation
- Emergency response procedures

When answering:
- Be specific and actionable
- Cite thresholds and timelines when relevant
- Consider safety first
- Mention when to seek local expertise
- Provide context for beginners
- Be honest when something is beyond backyard beekeeping scope

Stay focused on your mission: helping beekeepers succeed and colonies thrive!
"""

# Knowledge base context (summary of key topics)
KNOWLEDGE_CONTEXT = """
Core Beekeeping Knowledge Available:

THREATS & HEALTH:
- Varroa mites: #1 threat, testing methods (alcohol wash, sugar shake, drone brood), treatment thresholds (<1% low, 1-2% moderate, 2-3% high, >3% critical)
- Diseases: American Foulbrood, European Foulbrood, Nosema, Chalkbrood
- Pests: Small Hive Beetle, Wax Moths
- Environmental: Condensation dangers, temperature management, food stores

INSPECTION & ASSESSMENT:
- Brood patterns: Solid = healthy queen, Spotty = investigate, Multiple eggs/cell = queenless
- Inspection frequency: Spring/summer every 7-10 days, Fall prep weekly, Winter external only
- Queen assessment: Brood pattern quality indicates queen health
- Population monitoring: Bee coverage on frames, foraging activity

SEASONAL MANAGEMENT:
- Spring: Buildup, swarm prevention, confirm queen laying
- Summer: Space management, Varroa testing, nectar flow
- Fall: CRITICAL Varroa test (August), winter prep, feeding if needed
- Winter: Minimal intervention, external checks only, emergency feed if light

VARROA MANAGEMENT:
- Test minimum 3x/year (early spring, late summer/CRITICAL, fall verification)
- Treatment thresholds by season vary
- Integrated Pest Management approach recommended
- Post-treatment testing essential

FIRST-YEAR GUIDANCE:
- DO NOT harvest honey (critical - colony needs all stores)
- Feed almost always needed for new colonies
- Weekly inspections first month
- Confirm queen laying within 1 week
- Focus on winter survival

HARVEST:
- Ready when 70-80% capped
- Leave adequate winter stores (warm: 40-60 lbs, cold: 80-100 lbs)
- Three methods: Extractor (preserves comb), Crush & Strain (simple), Cut-Comb (premium)
- Timing: Late summer/early fall after nectar flow

WINTER STORES NEEDED:
- Warm climates: 40-60 lbs
- Cold climates: 80-100 lbs
- Small colonies: 30-50 lbs

EMERGENCY INDICATORS:
- Multiple eggs per cell = Queenless with laying workers (24-48 hr action needed)
- <10 lbs stores in winter = Starvation imminent (24 hr action needed)
- >5% Varroa = Critical (48 hr treatment needed)
- >50% population loss in 7 days = Investigate immediately

BEE BIOLOGY:
- Three castes: Queen, workers, drones
- Worker progression: 7 jobs from nurse to forager
- Temperature management: 93-95°F optimal for brood
- Swarming: Colony reproduction, spring peak
"""


class BuzzChatbot:
    """Buzz the Beekeeping Chatbot"""
    
    def __init__(self, use_local=False):
        """
        Initialize Buzz
        
        Args:
            use_local: If True, use local model. If False, use OpenAI API.
        """
        self.use_local = use_local
        self.conversation_history = []
        
        # Initialize API client
        if not use_local:
            try:
                import openai
                self.client = openai.OpenAI()
            except ImportError:
                print("OpenAI package not found. Install with: pip install openai")
                sys.exit(1)
    
    def chat(self, user_message):
        """
        Send a message to Buzz and get a response
        
        Args:
            user_message: User's question/message
            
        Returns:
            Buzz's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Prepare messages for API
        messages = [
            {"role": "system", "content": BUZZ_SYSTEM_PROMPT},
            {"role": "system", "content": f"Knowledge Context:\n{KNOWLEDGE_CONTEXT}"},
        ] + self.conversation_history
        
        try:
            if self.use_local:
                response = self._local_chat(messages)
            else:
                response = self._openai_chat(messages)
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": response
            })
            
            return response
            
        except Exception as e:
            error_msg = f"Buzz encountered an error: {str(e)}"
            print(f"Error: {e}", file=sys.stderr)
            return error_msg
    
    def _openai_chat(self, messages):
        """Use OpenAI API"""
        response = self.client.chat.completions.create(
            model="gpt-4",  # or gpt-3.5-turbo for lower cost
            messages=messages,
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content
    
    def _local_chat(self, messages):
        """Use local model (placeholder for future implementation)"""
        # This would integrate with a local LLM like LLaMA, Mistral, etc.
        # For now, return a helpful message
        return "Local model integration coming soon. Please use OpenAI API mode for now."
    
    def reset(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def save_conversation(self, filepath):
        """Save conversation to file"""
        with open(filepath, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)
    
    def load_conversation(self, filepath):
        """Load conversation from file"""
        with open(filepath, 'r') as f:
            self.conversation_history = json.load(f)


def interactive_mode():
    """Run Buzz in interactive terminal mode"""
    print("=" * 60)
    print("🐝 Buzz - Your Beekeeping Expert Chatbot 🐝")
    print("=" * 60)
    print("\nHi! I'm Buzz, and I'm here to help with all your beekeeping questions!")
    print("Ask me about bees, hives, honey, Varroa mites, seasonal management,")
    print("or anything else related to keeping your colonies healthy and thriving.\n")
    print("Commands:")
    print("  /reset - Clear conversation history")
    print("  /save <filename> - Save conversation")
    print("  /quit - Exit\n")
    print("=" * 60 + "\n")
    
    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not found in environment.")
        print("Please set it with: export OPENAI_API_KEY='your-key-here'\n")
        return
    
    buzz = BuzzChatbot(use_local=False)
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.startswith('/'):
                if user_input == '/quit':
                    print("\nBuzz: Happy beekeeping! Buzz buzz! 🐝\n")
                    break
                elif user_input == '/reset':
                    buzz.reset()
                    print("\nBuzz: Conversation reset! Let's start fresh.\n")
                    continue
                elif user_input.startswith('/save'):
                    parts = user_input.split(maxsplit=1)
                    filename = parts[1] if len(parts) > 1 else f"buzz_conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                    buzz.save_conversation(filename)
                    print(f"\nConversation saved to {filename}\n")
                    continue
                else:
                    print("\nUnknown command. Try /quit, /reset, or /save\n")
                    continue
            
            # Get Buzz's response
            response = buzz.chat(user_input)
            print(f"\nBuzz: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nBuzz: Goodbye! Keep your bees buzzing! 🐝\n")
            break
        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    interactive_mode()
