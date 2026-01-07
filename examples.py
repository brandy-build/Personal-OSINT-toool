"""
Example usage of the OSINT Intelligence Agent.
Can be run directly: python examples/example_usage.py
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from src.agents import OSINTOrchestrator


async def example_investigate_domain():
    """Example: Investigate a domain."""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Domain Investigation")
    print("=" * 70)
    
    orchestrator = OSINTOrchestrator()
    
    try:
        target = "github.com"
        print(f"\nInvestigating domain: {target}")
        
        reports = await orchestrator.investigate(target, include_json=True)
        
        print(f"\n✓ Investigation complete!")
        print(f"Reports generated:")
        for report_type, path in reports.items():
            print(f"  - {report_type}: {path}")
            
    finally:
        await orchestrator.cleanup()


async def example_investigate_person():
    """Example: Investigate a person."""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Person Investigation")
    print("=" * 70)
    
    orchestrator = OSINTOrchestrator()
    
    try:
        target = "John Smith"
        print(f"\nInvestigating person: {target}")
        
        reports = await orchestrator.investigate(target, include_json=False)
        
        print(f"\n✓ Investigation complete!")
        print(f"Reports generated:")
        for report_type, path in reports.items():
            print(f"  - {report_type}: {path}")
            
    finally:
        await orchestrator.cleanup()


async def example_investigate_company():
    """Example: Investigate a company."""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Company Investigation")
    print("=" * 70)
    
    orchestrator = OSINTOrchestrator()
    
    try:
        target = "OpenAI Inc"
        print(f"\nInvestigating company: {target}")
        
        reports = await orchestrator.investigate(target)
        
        print(f"\n✓ Investigation complete!")
        print(f"Reports generated:")
        for report_type, path in reports.items():
            print(f"  - {report_type}: {path}")
            
    finally:
        await orchestrator.cleanup()


async def example_batch_investigation():
    """Example: Batch investigation of multiple targets."""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Batch Investigation")
    print("=" * 70)
    
    targets = [
        "example.com",
        "Alice Johnson",
        "Microsoft Corporation",
    ]
    
    for target in targets:
        print(f"\n{'─' * 70}")
        print(f"Investigating: {target}")
        print('─' * 70)
        
        orchestrator = OSINTOrchestrator()
        
        try:
            reports = await orchestrator.investigate(target)
            
            print(f"✓ Complete for '{target}'")
            print(f"  Reports: {list(reports.values())}")
            
        finally:
            await orchestrator.cleanup()


async def main():
    """Run examples."""
    load_dotenv()
    
    print("\n" + "=" * 70)
    print("AUTONOMOUS OSINT INTELLIGENCE AGENT - EXAMPLES")
    print("=" * 70)
    
    # Uncomment the example you want to run:
    
    # Investigation examples
    await example_investigate_domain()
    # await example_investigate_person()
    # await example_investigate_company()
    # await example_batch_investigation()
    
    print("\n" + "=" * 70)
    print("Examples complete!")
    print("=" * 70)
    print("\nCheck the 'output/' directory for generated reports.")


if __name__ == "__main__":
    asyncio.run(main())
