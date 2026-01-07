"""
LLM-based reasoning for pattern identification and intelligence generation.
"""

from typing import List, Dict, Any, Optional
from abc import ABC, abstractmethod
import os
import json
from datetime import datetime
from loguru import logger

from src.collectors.base import CollectedData


class BaseReasoner(ABC):
    """Abstract base class for reasoning engines."""

    def __init__(self, model: str = "gpt-4"):
        self.model = model
        self.conversation_history = []

    @abstractmethod
    async def analyze(
        self, collected_data: List[CollectedData], target: str
    ) -> Dict[str, Any]:
        """
        Analyze collected data and generate intelligence.
        
        Args:
            collected_data: List of CollectedData objects
            target: The investigation target
            
        Returns:
            Dictionary with analysis results
        """
        pass

    @abstractmethod
    async def identify_patterns(self, data: Dict[str, Any]) -> List[str]:
        """Identify patterns in the data."""
        pass

    @abstractmethod
    async def assess_risks(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Assess potential risks and threats."""
        pass

    def _prepare_data_context(self, collected_data: List[CollectedData]) -> str:
        """Prepare collected data as context for LLM."""
        context = "COLLECTED INTELLIGENCE DATA:\n\n"
        for data in collected_data:
            context += f"Source: {data.source}\n"
            context += f"Type: {data.data_type}\n"
            context += f"Content: {json.dumps(data.content, indent=2)}\n"
            context += f"Confidence: {data.confidence}\n"
            context += "---\n"
        return context
