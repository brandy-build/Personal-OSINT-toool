"""Data collectors for OSINT intelligence gathering."""

from .base import BaseCollector, CollectedData
from .web_collector import WebCollector
from .dns_collector import DNSCollector
from .search_collector import SearchCollector

__all__ = [
    "BaseCollector",
    "CollectedData",
    "WebCollector",
    "DNSCollector",
    "SearchCollector",
]
