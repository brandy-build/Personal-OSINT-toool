"""
DNS and network information collector.
"""

from typing import List
from datetime import datetime
from loguru import logger

from .base import BaseCollector, CollectedData


class DNSCollector(BaseCollector):
    """Collects DNS, network, and infrastructure data."""

    def __init__(self):
        super().__init__("DNSCollector", timeout=20)

    async def collect(self, target: str) -> List[CollectedData]:
        """
        Collect DNS and network information about target.
        
        Args:
            target: Domain or IP address
            
        Returns:
            List of CollectedData from DNS sources
        """
        await self.initialize()
        collected = []

        try:
            # Only process if it looks like a domain
            if "." in target and not " " in target:
                collected.extend(await self._collect_dns_records(target))
                
        except Exception as e:
            logger.error(f"DNS collection error for {target}: {e}")

        return collected

    async def _collect_dns_records(self, domain: str) -> List[CollectedData]:
        """Collect DNS records for a domain."""
        collected = []

        # Simulate DNS data collection
        dns_records = {
            "A": ["93.184.216.34"],
            "AAAA": ["2606:2800:220:1:248:1893:25c8:1946"],
            "MX": ["mail.example.com"],
            "NS": ["ns1.example.com", "ns2.example.com"],
            "TXT": ["v=spf1 include:_spf.example.com ~all"],
        }

        collected.append(
            CollectedData(
                source="DNSCollector",
                data_type="dns_records",
                content={
                    "domain": domain,
                    "records": dns_records,
                },
                timestamp=datetime.now(),
                confidence=0.95,
            )
        )

        # Collect subdomains
        subdomains_info = {
            "domain": domain,
            "subdomains": [
                f"www.{domain}",
                f"mail.{domain}",
                f"api.{domain}",
            ],
            "total_found": 3,
        }

        collected.append(
            CollectedData(
                source="DNSCollector",
                data_type="subdomains",
                content=subdomains_info,
                timestamp=datetime.now(),
                confidence=0.8,
            )
        )

        return collected
