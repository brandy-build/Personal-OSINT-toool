"""
Interactive test script to validate the OSINT Agent.
Run: python test_agent.py
"""

import asyncio
import sys
import json
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.agents import OSINTOrchestrator
from src.collectors import WebCollector, DNSCollector, SearchCollector
from src.reasoning import OpenAIReasoner
from loguru import logger
from dotenv import load_dotenv


def setup_logger():
    """Configure logger."""
    logger.remove()
    logger.add(
        sys.stdout,
        format="<level>{level: <8}</level> | <cyan>{name}:{function}</cyan> - <level>{message}</level>",
        level="INFO"
    )


async def test_collectors():
    """Test individual collectors."""
    print("\n" + "="*60)
    print("TEST 1: Individual Collectors")
    print("="*60)
    
    target = "example.com"
    print(f"\nTesting collectors with target: {target}\n")
    
    # Test WebCollector
    print("→ Testing WebCollector...")
    web_collector = WebCollector()
    await web_collector.initialize()
    web_data = await web_collector.collect(target)
    await web_collector.cleanup()
    print(f"  ✓ Collected {len(web_data)} items")
    for item in web_data:
        print(f"    - {item.data_type} (confidence: {item.confidence})")
    
    # Test DNSCollector
    print("\n→ Testing DNSCollector...")
    dns_collector = DNSCollector()
    await dns_collector.initialize()
    dns_data = await dns_collector.collect(target)
    await dns_collector.cleanup()
    print(f"  ✓ Collected {len(dns_data)} items")
    for item in dns_data:
        print(f"    - {item.data_type} (confidence: {item.confidence})")
    
    # Test SearchCollector
    print("\n→ Testing SearchCollector...")
    search_collector = SearchCollector()
    await search_collector.initialize()
    search_data = await search_collector.collect(target)
    await search_collector.cleanup()
    print(f"  ✓ Collected {len(search_data)} items")
    for item in search_data:
        print(f"    - {item.data_type} (confidence: {item.confidence})")
    
    print(f"\n✓ Collectors test passed!")
    return True


async def test_reasoning():
    """Test reasoning engine."""
    print("\n" + "="*60)
    print("TEST 2: Reasoning Engine")
    print("="*60)
    
    print("\n→ Testing OpenAIReasoner...")
    
    reasoner = OpenAIReasoner()
    
    # Get some sample data
    web_collector = WebCollector()
    await web_collector.initialize()
    sample_data = await web_collector.collect("example.com")
    await web_collector.cleanup()
    
    # Run analysis
    analysis = await reasoner.analyze(sample_data, "example.com")
    
    print(f"\n  ✓ Analysis complete")
    print(f"    - Patterns identified: {len(analysis.get('patterns', []))}")
    print(f"    - Risks assessed: {len(analysis.get('risks', []))}")
    print(f"    - Key findings: {len(analysis.get('key_findings', []))}")
    
    print(f"\n✓ Reasoning test passed!")
    return True


async def test_orchestrator():
    """Test full orchestrator."""
    print("\n" + "="*60)
    print("TEST 3: Full Orchestrator")
    print("="*60)
    
    target = "example.com"
    print(f"\nTesting full investigation on: {target}\n")
    
    orchestrator = OSINTOrchestrator()
    
    try:
        reports = await orchestrator.investigate(target, include_json=True)
        
        print(f"\n✓ Investigation complete!")
        print(f"  Generated reports:")
        for report_type, path in reports.items():
            print(f"    - {report_type}: {path}")
            # Verify file exists
            if Path(path).exists():
                file_size = Path(path).stat().st_size
                print(f"      (size: {file_size:,} bytes)")
        
        # Verify report content
        if "markdown" in reports:
            with open(reports["markdown"], "r") as f:
                content = f.read()
                if "Executive Summary" in content and "Risk Assessment" in content:
                    print(f"\n✓ Report content validation passed!")
                else:
                    print(f"\n⚠ Report missing expected sections")
        
        return True
        
    finally:
        await orchestrator.cleanup()


async def test_end_to_end():
    """End-to-end test with different targets."""
    print("\n" + "="*60)
    print("TEST 4: End-to-End Investigation")
    print("="*60)
    
    test_targets = [
        "google.com",
        "John Doe",
    ]
    
    for target in test_targets:
        print(f"\nInvestigating: {target}")
        
        orchestrator = OSINTOrchestrator()
        
        try:
            reports = await orchestrator.investigate(target)
            print(f"  ✓ Success - {len(reports)} report(s) generated")
            
        except Exception as e:
            print(f"  ✗ Failed: {e}")
            return False
            
        finally:
            await orchestrator.cleanup()
    
    print(f"\n✓ End-to-end test passed!")
    return True


async def run_all_tests():
    """Run all tests."""
    load_dotenv()
    setup_logger()
    
    print("\n" + "="*60)
    print("OSINT INTELLIGENCE AGENT - TEST SUITE")
    print("="*60)
    
    results = {}
    
    try:
        results["collectors"] = await test_collectors()
    except Exception as e:
        logger.error(f"Collectors test failed: {e}")
        results["collectors"] = False
    
    try:
        results["reasoning"] = await test_reasoning()
    except Exception as e:
        logger.error(f"Reasoning test failed: {e}")
        results["reasoning"] = False
    
    try:
        results["orchestrator"] = await test_orchestrator()
    except Exception as e:
        logger.error(f"Orchestrator test failed: {e}")
        results["orchestrator"] = False
    
    try:
        results["end_to_end"] = await test_end_to_end()
    except Exception as e:
        logger.error(f"End-to-end test failed: {e}")
        results["end_to_end"] = False
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"  {test_name:20} {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("ALL TESTS PASSED ✓")
    else:
        print("SOME TESTS FAILED ✗")
    print("="*60)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    exit_code = asyncio.run(run_all_tests())
    sys.exit(exit_code)
