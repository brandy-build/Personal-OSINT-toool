"""
Orchestration module for coordinating collectors and reasoning engines.
"""

from typing import List, Dict, Any, Optional
import asyncio
from datetime import datetime
from loguru import logger

from src.collectors import WebCollector, DNSCollector, SearchCollector
from src.collectors.base import CollectedData
from src.reasoning import OpenAIReasoner
from src.reports import ReportGenerator


class OSINTOrchestrator:
    """Orchestrates data collection, analysis, and reporting."""

    def __init__(self):
        # Initialize collectors
        self.collectors = [
            WebCollector(),
            DNSCollector(),
            SearchCollector(),
        ]
        
        # Initialize reasoning engine
        self.reasoner = OpenAIReasoner()
        
        # Initialize report generator
        self.report_generator = ReportGenerator()
        
        logger.info("OSINT Orchestrator initialized")

    async def investigate(
        self, target: str, include_json: bool = False
    ) -> Dict[str, str]:
        """
        Conduct a full OSINT investigation on target.
        
        Args:
            target: Person name, company name, or domain to investigate
            include_json: Whether to also generate JSON export
            
        Returns:
            Dictionary with paths to generated reports
        """
        logger.info(f"Starting investigation for target: {target}")
        
        try:
            # Phase 1: Data Collection
            logger.info("Phase 1: Data Collection")
            collected_data = await self._collect_data(target)
            logger.info(f"Collected {len(collected_data)} data items from {len(self.collectors)} sources")
            
            # Phase 2: Analysis & Reasoning
            logger.info("Phase 2: Analysis & Reasoning")
            analysis = await self.reasoner.analyze(collected_data, target)
            logger.info("Analysis complete")
            
            # Phase 3: Report Generation
            logger.info("Phase 3: Report Generation")
            reports = await self._generate_reports(analysis, target, include_json)
            logger.info(f"Reports generated: {reports}")
            
            return reports
            
        except Exception as e:
            logger.error(f"Investigation failed for {target}: {e}")
            raise

    async def _collect_data(self, target: str) -> List[CollectedData]:
        """
        Collect data from all configured collectors.
        
        Args:
            target: The investigation target
            
        Returns:
            List of CollectedData from all sources
        """
        collected_data = []
        
        # Run all collectors concurrently
        tasks = [collector.collect(target) for collector in self.collectors]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Process results
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Collector {i} failed: {result}")
            else:
                collected_data.extend(result)
                logger.info(f"Collector {i} ({self.collectors[i].name}): {len(result)} items")
        
        # Cleanup
        cleanup_tasks = [collector.cleanup() for collector in self.collectors]
        await asyncio.gather(*cleanup_tasks, return_exceptions=True)
        
        return collected_data

    async def _generate_reports(
        self, analysis: Dict[str, Any], target: str, include_json: bool = False
    ) -> Dict[str, str]:
        """
        Generate all reports.
        
        Args:
            analysis: Analysis results
            target: Investigation target
            include_json: Whether to generate JSON export
            
        Returns:
            Dictionary with report paths
        """
        reports = {}
        
        # Generate markdown report
        md_path = self.report_generator.generate_report(analysis, target)
        reports["markdown"] = md_path
        
        # Generate JSON export if requested
        if include_json:
            json_path = self.report_generator.generate_json_export(analysis, target)
            reports["json"] = json_path
        
        return reports

    async def cleanup(self):
        """Clean up resources."""
        for collector in self.collectors:
            await collector.cleanup()
        logger.info("Orchestrator cleanup complete")
