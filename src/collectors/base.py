"""
Base classes for data collection modules.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime
import asyncio
import aiohttp
from loguru import logger


@dataclass
class CollectedData:
    """Container for collected data from a single source."""
    source: str
    data_type: str
    content: Dict[str, Any]
    timestamp: datetime
    confidence: float = 0.8
    metadata: Dict[str, Any] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "source": self.source,
            "data_type": self.data_type,
            "content": self.content,
            "timestamp": self.timestamp.isoformat(),
            "confidence": self.confidence,
            "metadata": self.metadata or {},
        }


class BaseCollector(ABC):
    """Abstract base class for all data collectors."""

    def __init__(self, name: str, timeout: int = 30):
        self.name = name
        self.timeout = timeout
        self.session: Optional[aiohttp.ClientSession] = None

    async def initialize(self):
        """Initialize async session and resources."""
        if not self.session:
            self.session = aiohttp.ClientSession(
                timeout=aiohttp.ClientTimeout(total=self.timeout)
            )
        logger.info(f"Initialized {self.name} collector")

    async def cleanup(self):
        """Clean up resources."""
        if self.session:
            await self.session.close()
        logger.info(f"Cleaned up {self.name} collector")

    @abstractmethod
    async def collect(self, target: str) -> List[CollectedData]:
        """
        Collect data from public sources.
        
        Args:
            target: Person name, company name, or domain to investigate
            
        Returns:
            List of CollectedData objects
        """
        pass

    async def _fetch_json(self, url: str, headers: Dict = None, params: Dict = None) -> Dict:
        """Helper method to fetch JSON from URL."""
        try:
            async with self.session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    logger.warning(f"Failed to fetch {url}: Status {response.status}")
                    return {}
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return {}

    async def _fetch_text(self, url: str, headers: Dict = None) -> str:
        """Helper method to fetch text from URL."""
        try:
            async with self.session.get(url, headers=headers) as response:
                if response.status == 200:
                    return await response.text()
                else:
                    logger.warning(f"Failed to fetch {url}: Status {response.status}")
                    return ""
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return ""
