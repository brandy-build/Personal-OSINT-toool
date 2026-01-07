"""
Report generation and formatting for intelligence briefings.
"""

from typing import Dict, Any, List
from datetime import datetime
import json
import os
from pathlib import Path
from loguru import logger


class ReportGenerator:
    """Generates markdown intelligence reports."""

    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)

    def generate_report(self, analysis: Dict[str, Any], target: str) -> str:
        """
        Generate a markdown intelligence report.
        
        Args:
            analysis: Dictionary with analysis results
            target: The investigation target
            
        Returns:
            Path to generated report file
        """
        logger.info(f"Generating intelligence report for {target}")

        report_content = self._build_report_content(analysis, target)
        
        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        sanitized_target = target.replace("/", "_").replace(" ", "_")
        filename = f"intel_report_{sanitized_target}_{timestamp}.md"
        filepath = self.output_dir / filename

        # Write report
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(report_content)

        logger.info(f"Report generated: {filepath}")
        return str(filepath)

    def _build_report_content(self, analysis: Dict[str, Any], target: str) -> str:
        """Build the markdown report content."""
        report = []
        
        # Header
        report.append("# OSINT Intelligence Report")
        report.append("")
        report.append(f"**Target:** {target}")
        report.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"**Classification:** UNCLASSIFIED")
        report.append("")
        report.append("---")
        report.append("")

        # Executive Summary
        report.append("## Executive Summary")
        report.append("")
        report.append(f"This intelligence report provides a comprehensive analysis of publicly available")
        report.append(f"information about **{target}** gathered through automated OSINT collection and")
        report.append(f"LLM-powered analysis.")
        report.append("")

        # Data Summary Section
        if "data_summary" in analysis:
            report.append("## Data Summary")
            report.append("")
            summary = analysis["data_summary"]
            report.append(f"- **Total Sources:** {summary.get('total_sources', 0)}")
            report.append(f"- **Data Types:** {', '.join(summary.get('data_types', []))}")
            report.append(f"- **Average Confidence:** {summary.get('average_confidence', 0):.2%}")
            report.append("")

        # Key Findings
        if "key_findings" in analysis:
            report.append("## Key Findings")
            report.append("")
            for finding in analysis["key_findings"]:
                report.append(f"- {finding}")
            report.append("")

        # Pattern Analysis
        if "patterns" in analysis:
            report.append("## Identified Patterns")
            report.append("")
            for pattern in analysis["patterns"]:
                report.append(f"- {pattern}")
            report.append("")

        # Risk Assessment
        if "risks" in analysis:
            report.append("## Risk Assessment")
            report.append("")
            for risk in analysis["risks"]:
                report.append(f"### {risk.get('risk_type', 'Unknown Risk')}")
                report.append(f"**Severity:** `{risk.get('severity', 'unknown').upper()}`")
                report.append("")
                report.append(f"{risk.get('description', 'No description')}")
                report.append("")
                report.append(f"**Mitigation:** {risk.get('mitigation', 'N/A')}")
                report.append("")

        # Methodology
        report.append("## Methodology")
        report.append("")
        report.append("This report was generated using the Autonomous OSINT Intelligence Agent,")
        report.append("which employs the following approach:")
        report.append("")
        report.append("1. **Data Collection:** Automated gathering from public sources including:")
        report.append("   - Web pages and public databases")
        report.append("   - DNS and network infrastructure")
        report.append("   - Search engines and social media signals")
        report.append("")
        report.append("2. **Analysis:** LLM-powered reasoning to:")
        report.append("   - Identify patterns and correlations")
        report.append("   - Assess security risks and threats")
        report.append("   - Generate actionable intelligence")
        report.append("")

        # Limitations
        report.append("## Limitations")
        report.append("")
        report.append("- Analysis is based solely on publicly available information")
        report.append("- Confidence scores reflect data source reliability")
        report.append("- Information accuracy depends on source currency")
        report.append("- No private or restricted data has been accessed")
        report.append("")

        # Footer
        report.append("---")
        report.append("")
        report.append("**Disclaimer:** This report contains information gathered from public sources.")
        report.append("Verify all findings through independent research before taking action.")
        report.append("")
        report.append(f"*Report generated by Autonomous OSINT Intelligence Agent*")

        return "\n".join(report)

    def generate_json_export(self, analysis: Dict[str, Any], target: str) -> str:
        """
        Generate JSON export of analysis.
        
        Args:
            analysis: Dictionary with analysis results
            target: The investigation target
            
        Returns:
            Path to JSON file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        sanitized_target = target.replace("/", "_").replace(" ", "_")
        filename = f"intel_report_{sanitized_target}_{timestamp}.json"
        filepath = self.output_dir / filename

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(analysis, f, indent=2, default=str)

        logger.info(f"JSON export generated: {filepath}")
        return str(filepath)
