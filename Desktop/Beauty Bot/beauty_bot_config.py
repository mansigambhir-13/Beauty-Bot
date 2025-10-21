#!/usr/bin/env python3
"""
Beauty Bot Configuration Management
Handles environment variables and configuration validation
"""

import os
from pathlib import Path
from typing import Dict, Any, List
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

# MCP Server Configuration
MCP_SERVER_NAME = os.getenv('MCP_SERVER_NAME', 'beauty-bot-server')
MCP_SERVER_VERSION = os.getenv('MCP_SERVER_VERSION', '1.0.0')

# AI Model Configuration
MODEL_NAME = os.getenv('MODEL_NAME', 'gpt-4o-mini')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
AZURE_OPENAI_API_KEY = os.getenv('AZURE_OPENAI_API_KEY')
AZURE_OPENAI_ENDPOINT = os.getenv('AZURE_OPENAI_ENDPOINT')

def validate_configuration() -> Dict[str, Any]:
    """Validate configuration"""
    errors = []
    
    # Check for OpenAI API key
    if not OPENAI_API_KEY and not AZURE_OPENAI_API_KEY:
        errors.append("OpenAI API key is required (OPENAI_API_KEY or AZURE_OPENAI_API_KEY)")
    
    return {
        'valid': len(errors) == 0,
        'errors': errors
    }

def check_environment() -> bool:
    """Check environment configuration"""
    validation = validate_configuration()
    return validation['valid']

def get_config_summary() -> Dict[str, Any]:
    """Get configuration summary"""
    return {
        'mcp_server': {
            'name': MCP_SERVER_NAME,
            'version': MCP_SERVER_VERSION
        },
        'ai_model': {
            'model_name': MODEL_NAME,
            'openai_configured': bool(OPENAI_API_KEY),
            'azure_configured': bool(AZURE_OPENAI_API_KEY)
        }
    }