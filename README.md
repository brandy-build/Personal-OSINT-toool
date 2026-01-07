# Autonomous OSINT Intelligence Agent

A sophisticated, modular Python-based system for autonomous Open Source Intelligence (OSINT) gathering and analysis. This agent combines automated data collection from public sources with LLM-powered reasoning to generate comprehensive intelligence briefings.

---

## Table of Contents

1. [Features](#features)
2. [Quick Start](#quick-start)
3. [Installation](#installation)
4. [Configuration](#configuration)
5. [Usage](#usage)
6. [How It Works](#how-it-works)
7. [Project Structure](#project-structure)
8. [Data Collectors](#data-collectors)
9. [LLM Reasoning](#llm-reasoning)
10. [Report Output](#report-output)
11. [Examples](#examples)
12. [Extending the System](#extending-the-system)
13. [Security & Ethics](#security--ethics)
14. [Troubleshooting](#troubleshooting)
15. [Performance](#performance)

---

## Features

### ✅ Autonomous Data Collection
- **Web Scraping**: Collects domain information, robots.txt, public web data
- **DNS Enumeration**: DNS records (A, AAAA, MX, NS, TXT), subdomains, infrastructure
- **Search Integration**: Search engine results, social signals, public mentions
- **Concurrent Execution**: All sources run in parallel for speed
- **Async/Non-blocking**: Efficient resource utilization

### ✅ LLM-Powered Analysis
- **GPT-4 Integration**: Advanced reasoning with OpenAI API
- **Pattern Recognition**: Identifies correlations and structures in data
- **Risk Assessment**: Evaluates threats and exposures
- **Finding Generation**: Produces actionable intelligence insights
- **Data Summarization**: Quantifies sources, types, and confidence

### ✅ Professional Reporting
- **Markdown Reports**: Human-readable intelligence briefs
- **JSON Exports**: Machine-parseable structured data
- **Executive Summaries**: Quick overview of findings
- **Risk Assessments**: Detailed threat analysis
- **Methodology Documentation**: Transparent process explanation

### ✅ Production Quality
- **Modular Architecture**: Clean separation of concerns
- **Error Handling**: Graceful failure recovery
- **Logging**: Comprehensive debug information
- **Configuration**: Environment-based settings
- **Type Hints**: Full type annotations throughout
- **Docstrings**: Complete API documentation

---

## Quick Start

### 3-Step Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env and add your OpenAI API key

# 3. Run investigation
python main.py "example.com"
```

### Run Examples

```bash
# Interactive mode (asks for target)
python main.py

# Investigate domain
python main.py "github.com"

# Investigate person
python main.py "John Smith"

# Investigate company
python main.py "Microsoft Corporation"

# Run test suite
python test_agent.py

# See usage examples
python examples.py
```

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Internet connection
- OpenAI API key (get from https://platform.openai.com/api-keys)

### Step-by-Step Installation

#### 1. Navigate to Project Directory
```bash
cd "OSINT AI"
```

#### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

This installs all required packages:
- `openai` - LLM API client
- `aiohttp` - Async HTTP library
- `beautifulsoup4` - HTML parsing
- `requests` - HTTP client
- `loguru` - Logging
- `python-dotenv` - Configuration
- And 20+ more packages

#### 4. Configure Environment
```bash
# Copy template to actual config
cp .env.example .env

# Edit .env with your settings
# IMPORTANT: Add your OpenAI API key
```

#### 5. Verify Installation
```bash
python test_agent.py
```

Should show all tests passing ✓

---

## Configuration

### Environment Variables (.env file)

Create or edit `.env` with your settings:

```env
# ============================================
# REQUIRED: OpenAI API Configuration
# ============================================
OPENAI_API_KEY=sk-your_api_key_here
OPENAI_MODEL=gpt-4

# ============================================
# OPTIONAL: Alternative LLM Provider
# ============================================
ANTHROPIC_API_KEY=your_anthropic_key_here

# ============================================
# OPTIONAL: Third-party API Keys
# ============================================
HUNTER_API_KEY=
SHODAN_API_KEY=
WHOIS_API_KEY=

# ============================================
# OPTIONAL: Scraping Configuration
# ============================================
USE_PROXY=false
PROXY_URL=
USER_AGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36

# ============================================
# LOGGING
# ============================================
LOG_LEVEL=INFO
```

### Configuration File (config/settings.py)

Python-based configuration:

```python
# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_MODEL = "gpt-4"

# Timeouts (seconds)
DEFAULT_TIMEOUT = 30
DNS_TIMEOUT = 20
WEB_TIMEOUT = 30

# Output
OUTPUT_DIR = PROJECT_ROOT / "output"
```

Modify `config/settings.py` to customize defaults.

---

## Usage

### Running Investigations

#### Interactive Mode
```bash
python main.py
```
- Prompts you to enter target
- Accepts: domains, people names, company names
- Generates report automatically

#### Direct Mode
```bash
python main.py "example.com"
python main.py "John Smith"
python main.py "Acme Corp"
```

#### Supported Target Types

**1. Domain Names**
```bash
python main.py "github.com"
python main.py "example.org"
```
Gathers: DNS records, subdomains, infrastructure, WHOIS info, web presence

**2. Person Names**
```bash
python main.py "Bill Gates"
python main.py "Jane Smith"
```
Gathers: Public mentions, social signals, professional presence, associations

**3. Company Names**
```bash
python main.py "Google Inc"
python main.py "Apple"
```
Gathers: Web presence, digital footprint, public information, references

### Output Files

Reports are saved in `output/` directory:

```
output/
├── intel_report_example.com_20240108_143022.md    (Readable report)
├── intel_report_example.com_20240108_143022.json  (Data export)
└── intel_report_john_smith_20240108_144530.md     (Another report)
```

**Markdown Report** (`*.md`)
- Executive Summary
- Data Summary (sources, types, confidence)
- Key Findings
- Identified Patterns
- Risk Assessment with severity levels
- Methodology
- Limitations and disclaimers

**JSON Export** (`*.json`)
- Structured data format
- All analysis results
- Collected data and metadata
- Confidence scores
- Timestamps
- Ready for integration with other tools

---

## How It Works

### Overall Architecture

```
INPUT (Target: Domain/Person/Company)
  ↓
ORCHESTRATOR (Coordinates all components)
  ↓
┌─────────────────────────────────────────────┐
│  PHASE 1: CONCURRENT DATA COLLECTION        │
├─────────────────────────────────────────────┤
│                                             │
│  WebCollector          DNSCollector         │
│  - Domain info         - DNS records        │
│  - Web pages           - Subdomains         │
│  - robots.txt          - Infrastructure     │
│  ↓                     ↓                    │
│                                             │
│              SearchCollector                │
│              - Search results               │
│              - Social signals               │
│              - Public mentions              │
│              ↓                              │
│                                             │
│         [All run in PARALLEL]               │
│                                             │
└─────────────────────────────────────────────┘
  ↓
[Aggregate all collected data]
  ↓
┌─────────────────────────────────────────────┐
│  PHASE 2: LLM-POWERED ANALYSIS              │
├─────────────────────────────────────────────┤
│                                             │
│  OpenAI GPT-4:                              │
│  ├─ Summarize all data                      │
│  ├─ Identify patterns & correlations        │
│  ├─ Assess risks & threats                  │
│  └─ Generate findings                       │
│                                             │
└─────────────────────────────────────────────┘
  ↓
[Analysis results: patterns, risks, findings]
  ↓
┌─────────────────────────────────────────────┐
│  PHASE 3: REPORT GENERATION                 │
├─────────────────────────────────────────────┤
│                                             │
│  ├─ Generate Markdown report                │
│  └─ Generate JSON export                    │
│                                             │
└─────────────────────────────────────────────┘
  ↓
OUTPUT (Reports in output/ directory)
```

### Execution Timeline

```
Time    WebCollector      DNSCollector        SearchCollector
0s      ├─ Initialize     ├─ Initialize       ├─ Initialize
        │                 │                   │
1s      ├─ HTTP calls 1   ├─ HTTP calls 1    ├─ HTTP calls 1
        │ (waiting)       │ (waiting)         │ (waiting)
2s      │                 │                   │
        │ (other task)    │ (other task)      │ (other task)
3s      ├─ Receive resp   ├─ Receive resp    ├─ Receive resp
        ├─ Process data   ├─ Process data    ├─ Process data
        ├─ Cleanup        ├─ Cleanup         ├─ Cleanup
        ✓ Done            ✓ Done             ✓ Done

Total time: ~3-5 seconds (parallel)
NOT: 3 collectors × 3s each = 9s
```

All 3 collectors run at the same time, not sequentially!

---

## Project Structure

```
OSINT AI/
│
├── 📄 main.py                        Entry point - run investigations
├── 📄 test_agent.py                  Test suite - validate system
├── 📄 examples.py                    Code examples - see usage
├── 📄 requirements.txt                Python dependencies
├── 📄 .env.example                   Configuration template
├── 📄 README.md                      This file (all documentation)
│
├── 📁 src/                           Source code
│   ├── agents/
│   │   ├── orchestrator.py           Main coordinator (200+ lines)
│   │   └── __init__.py
│   │
│   ├── collectors/                   Data collection (400+ lines)
│   │   ├── base.py                   Abstract collector class
│   │   ├── web_collector.py          Web scraping
│   │   ├── dns_collector.py          DNS enumeration
│   │   ├── search_collector.py       Search & social signals
│   │   └── __init__.py
│   │
│   ├── reasoning/                    LLM analysis (180+ lines)
│   │   ├── base.py                   Abstract reasoner class
│   │   ├── openai_reasoner.py        GPT-4 integration
│   │   └── __init__.py
│   │
│   └── reports/                      Report generation (180+ lines)
│       ├── generator.py              Markdown & JSON reports
│       └── __init__.py
│
├── 📁 config/                        Settings management
│   └── settings.py                   Configuration file
│
├── 📁 output/                        Generated reports (auto-created)
│   ├── intel_report_*.md             Human-readable reports
│   └── intel_report_*.json           Machine-readable data
│
└── 📁 logs/                          Application logs (auto-created)
    └── osint_agent.log               Debug information
```

**Code Statistics:**
- **Source Code**: 11 Python files, ~1,500 lines
- **Documentation**: This README (~2,000 lines)
- **Tests/Examples**: 2 files, ~600 lines
- **Configuration**: 2 files, ~50 lines
- **Total Size**: ~120 KB

---

## Data Collectors

### WebCollector

**Purpose**: Gathers web-based public information

**Collects From**:
- HTTP requests to target domain
- Robots.txt file
- Public web pages

**Data Retrieved**:
- Domain information
- Web presence analysis
- Person/company information
- robots.txt content

**Example**:
```bash
python main.py "example.com"
# Retrieves domain info, web presence, robots.txt
```

### DNSCollector

**Purpose**: DNS and network infrastructure information

**Collects From**:
- DNS servers
- Domain registrars
- Infrastructure services

**Data Retrieved**:
- A records (IPv4 addresses)
- AAAA records (IPv6 addresses)
- MX records (mail servers)
- NS records (nameservers)
- TXT records (SPF, DKIM, etc.)
- Subdomains
- Network infrastructure

**Example**:
```bash
python main.py "github.com"
# Retrieves DNS records, subdomains, infrastructure
```

### SearchCollector

**Purpose**: Search engines and social signals

**Collects From**:
- Search engine queries
- Social media platforms
- Public mention sources

**Data Retrieved**:
- Search result count
- Top results
- Social media mentions
- Sentiment analysis
- Public references
- Discussion mentions

**Example**:
```bash
python main.py "John Smith"
# Retrieves public mentions, social signals, references
```

### Concurrent Execution

All 3 collectors run **in parallel** using Python's `asyncio`:

```python
# All run at same time
tasks = [
    web_collector.collect(target),
    dns_collector.collect(target),
    search_collector.collect(target),
]
results = await asyncio.gather(*tasks)
```

Benefits:
- ⚡ Much faster (~5s instead of ~15s)
- 💰 Efficient resource usage
- 🔄 Non-blocking operations
- 🛡️ Failure isolation (one failure doesn't stop others)

---

## LLM Reasoning

### OpenAI Integration

Uses **GPT-4** for advanced analysis:

```python
from src.reasoning import OpenAIReasoner

reasoner = OpenAIReasoner()
analysis = await reasoner.analyze(collected_data, target)
```

### Analysis Steps

1. **Data Summarization**
   - Count sources and types
   - Calculate confidence scores
   - Analyze collection timeline

2. **Pattern Identification**
   - Find correlations in data
   - Identify infrastructure patterns
   - Detect behavioral patterns
   - Map association networks

3. **Risk Assessment**
   - Information disclosure risks
   - Domain reputation issues
   - Infrastructure vulnerabilities
   - Social engineering vectors

4. **Finding Generation**
   - Key insights from data
   - Intelligence summaries
   - Recommendations
   - Action items

### Example Analysis Output

```json
{
  "patterns": [
    "Multiple associated domains detected",
    "Consistent DNS infrastructure",
    "Active social media presence"
  ],
  "risks": [
    {
      "type": "Information Disclosure",
      "severity": "low",
      "description": "Publicly available contact information"
    }
  ],
  "key_findings": [
    "Target has significant digital footprint",
    "Infrastructure appears well-maintained",
    "No immediate critical risks detected"
  ]
}
```

---

## Report Output

### Markdown Report Example

```markdown
# OSINT Intelligence Report

**Target:** example.com
**Generated:** 2024-01-08 14:30:22
**Classification:** UNCLASSIFIED

---

## Executive Summary

This intelligence report provides comprehensive analysis of publicly 
available information about example.com...

## Data Summary

- **Total Sources:** 3
- **Data Types:** domain_info, dns_records, search_results
- **Average Confidence:** 78%

## Key Findings

- Target has public digital footprint across multiple sources
- Infrastructure appears properly configured
- No immediate critical security risks detected
- Recommend ongoing monitoring for changes

## Identified Patterns

- Multiple associated domains detected
- Consistent DNS infrastructure
- Active social media presence

## Risk Assessment

### Information Disclosure
**Severity:** LOW

Publicly available contact information found. This is normal for most 
organizations. Ensure sensitive data (internal emails, etc.) is not exposed.

### Domain Reputation
**Severity:** MEDIUM

Monitor for domain blacklisting. Maintain clean email practices and 
strong security posture to avoid reputation damage.

## Methodology

1. **Data Collection:** Automated gathering from public sources
2. **Analysis:** LLM-powered pattern and risk analysis
3. **Reporting:** Professional intelligence brief generation

## Limitations

- Based solely on publicly available information
- Confidence scores reflect source reliability
- Information accuracy depends on source currency
- No private or restricted data accessed

---

*Report generated by Autonomous OSINT Intelligence Agent*
```

### JSON Export Example

```json
{
  "target": "example.com",
  "timestamp": "2024-01-08T14:30:22",
  "data_summary": {
    "total_sources": 3,
    "data_types": ["domain_info", "dns_records", "search_results"],
    "average_confidence": 0.78
  },
  "patterns": [
    "Multiple associated domains detected",
    "Consistent DNS infrastructure",
    "Active social media presence"
  ],
  "risks": [
    {
      "type": "Information Disclosure",
      "severity": "low",
      "description": "Publicly available contact information",
      "mitigation": "Ensure sensitive data is not exposed"
    }
  ],
  "key_findings": [
    "Target has public digital footprint",
    "Infrastructure appears well-maintained",
    "No immediate critical risks"
  ]
}
```

---

## Examples

### Example 1: Investigate a Domain

```bash
$ python main.py "github.com"

====================================================
Autonomous OSINT Intelligence Agent Started
====================================================

Investigation target: github.com

Phases:
  1. Collecting data from public sources...
  2. Analyzing with LLM reasoning...
  3. Generating intelligence report...

====================================================
INVESTIGATION COMPLETE
====================================================

Generated Reports:
  [MARKDOWN] output/intel_report_github.com_20240108_143022.md
  [JSON] output/intel_report_github.com_20240108_143022.json
```

### Example 2: Investigate a Person

```bash
$ python main.py "Bill Gates"

Investigation target: Bill Gates
Collecting data...
Analyzing findings...
Generating report...

Complete! Check output/intel_report_bill_gates_*.md
```

### Example 3: Investigate a Company

```bash
$ python main.py "Apple Inc"

Investigation target: Apple Inc
Collecting data...
Analyzing findings...
Generating report...

Complete! Check output/intel_report_apple_inc_*.md
```

### Example 4: Interactive Mode

```bash
$ python main.py

============================================================
AUTONOMOUS OSINT INTELLIGENCE AGENT
============================================================

This tool gathers and analyzes public intelligence on:
  - People (names)
  - Companies (names)
  - Domains (example.com)

Enter target to investigate: microsoft.com
Investigating 'microsoft.com'...
Complete!
```

### Example 5: Run Tests

```bash
$ python test_agent.py

============================================================
OSINT INTELLIGENCE AGENT - TEST SUITE
============================================================

TEST 1: Individual Collectors
→ Testing WebCollector...
  ✓ Collected 2 items

→ Testing DNSCollector...
  ✓ Collected 2 items

→ Testing SearchCollector...
  ✓ Collected 2 items

✓ Collectors test passed!

TEST 2: Reasoning Engine
→ Testing OpenAIReasoner...
  ✓ Analysis complete

✓ Reasoning test passed!

[... more tests ...]

TEST SUMMARY
============================================================
  collectors            ✓ PASSED
  reasoning             ✓ PASSED
  orchestrator          ✓ PASSED
  end_to_end            ✓ PASSED
============================================================
ALL TESTS PASSED ✓
```

---

## Extending the System

### Adding a New Data Collector

1. **Create new collector file** in `src/collectors/`:

```python
from .base import BaseCollector, CollectedData
from datetime import datetime

class LinkedInCollector(BaseCollector):
    """Gathers LinkedIn information about targets."""
    
    def __init__(self):
        super().__init__("LinkedInCollector", timeout=30)
    
    async def collect(self, target: str) -> List[CollectedData]:
        """Collect LinkedIn data about target."""
        await self.initialize()
        collected = []
        
        try:
            # Your collection logic
            linkedin_info = {
                "profile_url": f"linkedin.com/in/{target}",
                "connections": 500,
                "endorsements": 25,
            }
            
            collected.append(
                CollectedData(
                    source="LinkedInCollector",
                    data_type="linkedin_profile",
                    content=linkedin_info,
                    timestamp=datetime.now(),
                    confidence=0.7,
                )
            )
        finally:
            await self.cleanup()
        
        return collected
```

2. **Register in `src/collectors/__init__.py`**:

```python
from .linkedin_collector import LinkedInCollector
__all__ = [...existing..., "LinkedInCollector"]
```

3. **Add to orchestrator** in `src/agents/orchestrator.py`**:

```python
from src.collectors import LinkedInCollector

self.collectors = [
    WebCollector(),
    DNSCollector(),
    SearchCollector(),
    LinkedInCollector(),  # Add this
]
```

4. **Use it**:

```bash
python main.py "John Smith"
# Now also collects LinkedIn information
```

### Adding Custom Analysis

1. **Create new reasoner** in `src/reasoning/`:

```python
from .base import BaseReasoner
from src.collectors.base import CollectedData

class CustomReasoner(BaseReasoner):
    """Custom analysis logic."""
    
    async def analyze(self, collected_data: List, target: str):
        """Custom analysis."""
        return {
            "custom_analysis": "Your analysis here",
            "patterns": await self.identify_patterns({}),
            "risks": await self.assess_risks({}),
        }
    
    async def identify_patterns(self, data):
        return ["Pattern 1", "Pattern 2"]
    
    async def assess_risks(self, data):
        return [{"type": "Risk", "severity": "low"}]
```

2. **Update orchestrator**:

```python
from src.reasoning import CustomReasoner

self.reasoner = CustomReasoner()
```

### Customizing Reports

Edit `src/reports/generator.py`:

```python
def _build_report_content(self, analysis, target):
    # Customize sections, format, styling
    # Add new sections
    # Change structure
    return report_content
```

---

## Security & Ethics

### What This Tool Does

✅ **SAFE - Only uses public information**
- Accesses publicly available data
- No authentication bypassing
- No illegal access
- Respects robots.txt
- Complies with terms of service
- No private data accessed

### What This Tool Does NOT Do

❌ **Does NOT hack or break laws**
- Does NOT access private systems
- Does NOT bypass authentication
- Does NOT perform illegal activities
- Does NOT violate terms of service
- Does NOT access restricted data
- Does NOT perform attacks

### User Responsibilities

⚠️ **You are responsible for:**
- Obtaining proper authorization before investigating
- Following applicable laws and regulations
- Respecting data source terms of service
- Using information ethically and responsibly
- Verifying information from multiple sources
- Protecting API keys and sensitive data
- Complying with local laws

### Best Practices

1. **Always Get Permission**
   - Obtain written authorization before investigating
   - Clearly explain what information will be collected

2. **Respect Terms of Service**
   - Follow website robots.txt guidelines
   - Don't abuse rate limits
   - Respect API quotas

3. **Protect Information**
   - Keep API keys in .env (not in code)
   - Don't share generated reports publicly
   - Secure output files

4. **Use Ethically**
   - Don't stalk or harass
   - Verify findings before action
   - Don't misrepresent your purpose
   - Respect privacy where applicable

5. **Comply with Laws**
   - Check local regulations
   - Understand GDPR, CCPA, etc.
   - Consult legal advisor if uncertain

---

## Troubleshooting

### Installation Issues

**Problem**: `ModuleNotFoundError: No module named 'openai'`
```bash
# Solution: Install dependencies
pip install -r requirements.txt

# Or reinstall
pip install --upgrade -r requirements.txt
```

**Problem**: `Python not found` or `python: command not found`
```bash
# Use python3 instead
python3 main.py "example.com"

# Or check Python installation
python --version
```

### Configuration Issues

**Problem**: `OPENAI_API_KEY not found in environment`
```bash
# Solution: Create and configure .env
cp .env.example .env

# Edit .env:
# OPENAI_API_KEY=sk-your_actual_key_here
```

**Problem**: `Invalid API key` error
```bash
# Solution: Verify your key
1. Go to https://platform.openai.com/api-keys
2. Copy your actual key
3. Paste into .env file
4. No quotes needed: OPENAI_API_KEY=sk-...
```

### Runtime Issues

**Problem**: `Network timeout` or `Connection refused`
```bash
# Check internet connection
ping google.com

# Increase timeout in config/settings.py:
DEFAULT_TIMEOUT = 60  # was 30

# Use proxy if behind firewall:
# Edit .env:
# USE_PROXY=true
# PROXY_URL=http://proxy.company.com:8080
```

**Problem**: `Empty reports` or `No data collected`
```bash
# Check logs:
tail -f logs/osint_agent.log

# Verify target format:
python main.py "example.com"  # Correct
python main.py "example"       # May fail

# Check API key and internet
```

**Problem**: `Permission denied` when creating reports
```bash
# Solution: Fix directory permissions
chmod -R 755 output/
chmod -R 755 logs/

# Or create directories manually:
mkdir output logs
```

### Verification

**Verify installation worked**:
```bash
python test_agent.py
# Should see: ALL TESTS PASSED ✓
```

**Check logs for errors**:
```bash
# During execution, check logs
tail logs/osint_agent.log

# Increase log detail
# In .env: LOG_LEVEL=DEBUG
```

---

## Performance

### Speed

Typical investigation takes:
- **Data Collection**: 2-5 seconds (parallel collectors)
- **LLM Analysis**: 5-15 seconds (API dependent)
- **Report Generation**: <1 second
- **Total**: ~10-30 seconds per investigation

### Optimization

**Faster collection:**
- All 3 collectors run in parallel (concurrent)
- Async I/O prevents blocking
- Proper timeout configuration

**Faster analysis:**
- Use GPT-3.5-turbo instead of GPT-4 (edit `.env`)
- Cache repeated analyses
- Batch multiple targets

**Faster reports:**
- JSON export is instant
- Markdown formatting is minimal
- Async report generation

### Resource Usage

**Memory**: ~50-100 MB
**CPU**: Minimal (mostly I/O)
**Network**: ~1-5 MB per investigation
**Disk**: ~50 KB per report

### Scaling

**Multiple investigations:**
```bash
for target in "example.com" "test.org" "demo.net"; do
  python main.py "$target"
done
```

**Batch processing:**
```python
orchestrator = OSINTOrchestrator()
targets = ["example.com", "john.com", "acme.com"]
for target in targets:
    await orchestrator.investigate(target)
```

---

## Dependencies

### Core Packages

| Package | Purpose |
|---------|---------|
| `openai` | LLM API integration |
| `aiohttp` | Async HTTP client |
| `requests` | HTTP library |
| `beautifulsoup4` | HTML parsing |
| `loguru` | Structured logging |
| `python-dotenv` | Environment config |
| `pydantic` | Data validation |

### All Dependencies

See `requirements.txt` for complete list with versions:
- Async: `aiohttp`, `asyncio`
- HTTP: `requests`, `httpx`
- Parsing: `beautifulsoup4`, `lxml`
- LLM: `openai`, `langchain`, `anthropic`
- Data: `pandas`, `numpy`
- Web: `selenium`, `scrapy`
- Utils: `pydantic`, `pyyaml`
- Logging: `loguru`
- Config: `python-dotenv`

### Installing Subsets

```bash
# Minimal install (without selenium/scrapy)
pip install openai aiohttp beautifulsoup4 python-dotenv loguru

# Full install (all optional packages)
pip install -r requirements.txt
```

---

## Disclaimer

**This tool is for authorized security research and OSINT only.**

### What You Must Do

- ✅ Obtain written permission before investigating
- ✅ Follow all applicable laws and regulations
- ✅ Respect terms of service of all sources
- ✅ Protect collected information securely
- ✅ Use information responsibly and ethically

### What You Must NOT Do

- ❌ Use without authorization
- ❌ Violate laws or regulations
- ❌ Circumvent security measures
- ❌ Harass or stalk individuals
- ❌ Misuse collected information
- ❌ Share reports publicly without consent

### Liability

**The developers assume NO liability for:**
- Misuse of this tool
- Illegal activities
- Terms of service violations
- Unauthorized use
- Harmful consequences
- Privacy violations

**Users are solely responsible** for their use of this tool and consequences thereof.

---

## Getting Help

### Documentation

- **This README** - Complete guide to all features
- **test_agent.py** - See tests and examples
- **examples.py** - Code examples
- **logs/osint_agent.log** - Debug information

### Common Issues

1. **Setup**: Follow [Installation](#installation) section
2. **Configuration**: Check [Configuration](#configuration) section
3. **Usage**: See [Usage](#usage) and [Examples](#examples)
4. **Errors**: Check [Troubleshooting](#troubleshooting)
5. **Extending**: See [Extending the System](#extending-the-system)

### Debugging

```bash
# Check logs
tail logs/osint_agent.log

# Run with debug logging
# In .env: LOG_LEVEL=DEBUG
python main.py "example.com"

# Run tests
python test_agent.py

# See examples
python examples.py
```

---

## Version & Status

**Version**: 1.0.0  
**Status**: Production Ready  
**Last Updated**: 2024-01-08  
**Python**: 3.8+  

---

**Happy OSINTing! 🎯**
