"""
Main entry point for the Autonomous OSINT Intelligence Agent.
"""

import asyncio
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv
from loguru import logger
from src.agents import OSINTOrchestrator


def setup_logging():
    """Configure logging."""
    logger.remove()  # Remove default handler
    logger.add(
        sys.stderr,
        format="<level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level="INFO",
    )
    logger.add(
        "logs/osint_agent.log",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="DEBUG",
        rotation="500 MB",
    )


async def main():
    """Main entry point."""
    # Load environment variables
    load_dotenv()
    
    # Setup logging
    setup_logging()
    Path("logs").mkdir(exist_ok=True)
    
    logger.info("=" * 60)
    logger.info("Autonomous OSINT Intelligence Agent Started")
    logger.info("=" * 60)
    
    # Get target from command line or interactive input
    if len(sys.argv) > 1:
        target = " ".join(sys.argv[1:])
    else:
        print("\n" + "=" * 60)
        print("AUTONOMOUS OSINT INTELLIGENCE AGENT")
        print("=" * 60)
        print("\nThis tool gathers and analyzes public intelligence on:")
        print("  - People (names)")
        print("  - Companies (names)")
        print("  - Domains (example.com)")
        print()
        target = input("Enter target to investigate: ").strip()
    
    if not target:
        logger.error("No target provided")
        return
    
    logger.info(f"Investigation target: {target}")
    
    # Initialize orchestrator
    orchestrator = OSINTOrchestrator()
    
    try:
        # Run investigation
        print(f"\nInvestigating '{target}'...")
        print("Phases:")
        print("  1. Collecting data from public sources...")
        print("  2. Analyzing with LLM reasoning...")
        print("  3. Generating intelligence report...")
        print()
        
        reports = await orchestrator.investigate(target, include_json=True)
        
        print("\n" + "=" * 60)
        print("INVESTIGATION COMPLETE")
        print("=" * 60)
        print("\nGenerated Reports:")
        for report_type, path in reports.items():
            print(f"  [{report_type.upper()}] {path}")
        print()
        
        logger.info(f"Investigation complete. Reports: {reports}")
        
        # Display report preview
        if "markdown" in reports:
            print("Preview of Markdown Report:")
            print("-" * 60)
            with open(reports["markdown"], "r", encoding="utf-8") as f:
                content = f.read()
                # Show first 1500 chars
                preview = content[:1500]
                print(preview)
                if len(content) > 1500:
                    print(f"\n... (truncated, see full report at {reports['markdown']})")
            print("-" * 60)
        
    except Exception as e:
        logger.error(f"Investigation failed: {e}", exc_info=True)
        print(f"\nError: {e}")
        return 1
    
    finally:
        await orchestrator.cleanup()
        logger.info("Agent shutdown complete")
    
    return 0


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
