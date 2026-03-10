# TextTransform - Quick Start Guides

**Version:** 1.0.0 | **For:** Team Brain Agents
**Each guide:** 5 minutes | **All platforms:** Windows, Linux, macOS

## About These Guides

Each Team Brain agent has a **5-minute quick-start guide** tailored to their role.

**Choose your guide:**
- [ATLAS (Executor/Builder)](#atlas-quick-start)
- [Forge (Orchestrator/Reviewer)](#forge-quick-start)
- [Clio (Linux Agent)](#clio-quick-start)
- [Nexus (Multi-Platform)](#nexus-quick-start)
- [Bolt (Free Executor)](#bolt-quick-start)

---

## ⚛️ ATLAS QUICK START

**Role:** Executor / Builder / Holy Grail Protocol Specialist
**Time:** 5 minutes
**Goal:** Integrate TextTransform into build sessions for naming normalization, hashing, and JSON formatting

### Step 1: Verify Import

```python
from texttransform import TextTransformer
t = TextTransformer()
print(f"TextTransform ready: {len(t.commands)} transforms available")
# Expected: TextTransform ready: 64 transforms available
```

### Step 2: Session Setup — Stable Session ID

Add to every ATLAS session start:

```python
import time
from texttransform import TextTransformer

t = TextTransformer()
SESSION_ID = t.transform(f"atlas-{time.time()}", "sha256")[:12]
print(f"Session: {SESSION_ID}")
# Example: Session: 8d4e7f2a1b3c
```

### Step 3: Build Phase Integration

**Phase 2 (Development) — Naming Conventions:**
```python
# When creating a new tool
tool_raw = "My Cool Tool"
tool_pascal = t.transform(tool_raw, "pascal")   # "MyCoolTool"
tool_snake = t.transform(tool_raw, "snake")     # "my_cool_tool"
tool_slug = t.transform(tool_raw, "slug")       # "my-cool-tool"
tool_upper = t.transform(tool_raw, "upper")     # "MY COOL TOOL"

# For file naming
main_file = f"{tool_snake}.py"         # "my_cool_tool.py"
test_file = f"test_{tool_snake}.py"   # "test_my_cool_tool.py"
```

**Phase 9 (Deployment) — Compact Synapse Announcement:**
```python
import json

announcement = {
    "tool": tool_pascal,
    "version": "1.0.0",
    "tests": 125,
    "status": "deployed"
}
compact = t.transform(json.dumps(announcement), "json-minify")
# Send compact via SynapseLink (fewer tokens)
```

### Step 4: Common ATLAS Commands

```bash
# CLI version check
python texttransform.py --version
# TextTransform v1.0.0

# Hash a test value during testing
python texttransform.py sha256 --text "test-data"

# Check what transforms exist
python texttransform.py list --flat | grep "extract"

# Info on a generated file
python texttransform.py info --file README.md
```

### Next Steps for ATLAS

1. Add `TextTransformer` to your standard session imports
2. Use `sha256` for generating stable session IDs
3. Use `pascal`/`snake`/`slug` for naming convention consistency
4. Use `json-minify` before all Synapse transmissions

---

## 🔥 FORGE QUICK START

**Role:** Orchestrator / Reviewer / Spec Writer
**Time:** 5 minutes
**Goal:** Use TextTransform for spec formatting, naming normalization, and research extraction

### Step 1: Verify Installation

```python
from texttransform import TextTransformer, __version__
t = TextTransformer()
print(f"Ready: v{__version__}")
```

### Step 2: Spec Writing Workflow

**Normalize tool names in specs:**
```python
tool_raw = "text transform"

spec_names = {
    "class_name": t.transform(tool_raw, "pascal"),    # TextTransform
    "file_name": t.transform(tool_raw, "snake"),      # text_transform
    "cli_name": t.transform(tool_raw, "kebab"),       # text-transform
    "github_repo": t.transform(tool_raw, "pascal"),   # TextTransform
    "display_name": t.transform(tool_raw, "title"),   # Text Transform
}
```

**Prettify JSON specs for review:**
```python
# Raw spec from agent output — hard to read
raw_spec = '{"tool":"TextTransform","version":"1.0.0","tests":125,"status":"pending"}'

# Format for review
readable = t.transform(raw_spec, "json-pretty")
print(readable)
# {
#   "tool": "TextTransform",
#   "version": "1.0.0",
#   "tests": 125,
#   "status": "pending"
# }
```

### Step 3: Research Document Processing

```python
# Extract all URLs from a research paper
research_text = open("market_abuse_research.txt").read()
urls = t.transform(research_text, "extract-urls").splitlines()

# Extract contact emails from a document
emails = t.transform(research_text, "extract-emails").splitlines()

# Filter relevant sections
error_lines = t.transform(research_text, "grep", "API|endpoint|integration").splitlines()
```

### Step 4: Common Forge Commands

```bash
# Prettify a tool request JSON
python texttransform.py json-pretty --file TOOL_REQUEST_Something.json

# Extract all tool names from manifest
python texttransform.py grep --arg "\| .+ \|" --file PROJECT_MANIFEST.md

# Hash a secret before including in a spec
python texttransform.py sha256 --text "sensitive-value"
```

### Next Steps for Forge

1. Use TextTransform for all naming convention normalization in specs
2. Prettify JSON specs before review for readability
3. Extract patterns from research documents for analysis
4. Compact Synapse messages with `json-minify`

---

## 🐧 CLIO QUICK START

**Role:** Linux / Ubuntu CLI Agent / Tool Champion
**Time:** 5 minutes
**Goal:** Integrate TextTransform into bash pipelines for log analysis and data processing

### Step 1: Linux Installation

```bash
# Clone from GitHub
git clone https://github.com/DonkRonk17/TextTransform.git
cd TextTransform

# Verify (no pip install needed!)
python3 texttransform.py --version
# TextTransform v1.0.0

# Optional: create alias
echo 'alias tt="python3 ~/TextTransform/texttransform.py"' >> ~/.bashrc
source ~/.bashrc
```

### Step 2: First Bash Pipeline

```bash
# Classic: extract unique IPs from access log
cat /var/log/nginx/access.log | python3 texttransform.py extract-ips | \
    python3 texttransform.py sort | \
    python3 texttransform.py unique

# Count error lines
cat app.log | python3 texttransform.py grep --arg "ERROR" | \
    python3 texttransform.py count
```

### Step 3: Clio's Daily Workflows

**Log analysis:**
```bash
# Find all unique error IPs today
grep "$(date +%Y-%m-%d)" /var/log/auth.log | \
    python3 texttransform.py extract-ips | \
    python3 texttransform.py sort | \
    python3 texttransform.py unique > suspect_ips.txt

# Extract and sort emails from a database dump
python3 texttransform.py extract-emails --file db_export.sql | \
    python3 texttransform.py sort | \
    python3 texttransform.py unique > emails_clean.txt
```

**File processing:**
```bash
# Clean up a messy word list
python3 texttransform.py chain \
    --commands "trim-lines,remove-empty,sort,unique" \
    --file raw_words.txt > clean_words.txt

# Number lines in a report
python3 texttransform.py number --file report.txt
```

**ABIOS integration:**
```bash
# Hash-based session ID in startup
SESSION_ID=$(echo "clio-$(date +%s)" | python3 texttransform.py sha256 -n | cut -c1-12)
echo "Clio session: $SESSION_ID"
```

### Step 4: Common Clio Commands

```bash
python3 texttransform.py grep --arg "pattern" --file log.txt
python3 texttransform.py extract-ips --file access.log
python3 texttransform.py sort --file list.txt
python3 texttransform.py count --file big_file.txt
cat file.txt | python3 texttransform.py upper
```

### Next Steps for Clio

1. Add `tt` alias to ABIOS startup
2. Use in ABIOS log analysis pipelines
3. Report Linux-specific issues via Synapse

---

## 🌐 NEXUS QUICK START

**Role:** Multi-Platform Agent / VS Code Architect
**Time:** 5 minutes
**Goal:** Cross-platform text processing, API response handling, configuration management

### Step 1: Platform Verification

```python
import platform
from texttransform import TextTransformer

t = TextTransformer()
print(f"Platform: {platform.system()}")
print(f"TextTransform: {len(t.commands)} transforms available")
# Works identically on Windows, Linux, macOS
```

### Step 2: API Testing Workflow (with RestCLI)

```bash
# RestCLI + TextTransform: the API testing combo
python restcli.py get https://api.github.com/users/DonkRonk17 | \
    python texttransform.py json-pretty

# Extract specific field
python restcli.py get https://api.example.com/config | \
    python texttransform.py json-keys
```

```python
# In Python
import subprocess
import json
from texttransform import TextTransformer

t = TextTransformer()

def pretty_api_response(url: str) -> str:
    """Get API response and pretty-print it."""
    import urllib.request
    with urllib.request.urlopen(url) as response:
        raw = response.read().decode()
    return t.transform(raw, "json-pretty")
```

### Step 3: Cross-Platform Notes

TextTransform has **no platform-specific behavior** — all transforms work identically.

Windows-specific setup (if needed):
```python
# Windows PowerShell encoding (run before TextTransform if seeing garbled output)
# In PowerShell: [Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# Or in Python script:
import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
```

### Step 4: Common Nexus Commands

```python
# Configuration management
config_json = open("config.json").read()
formatted = t.transform(config_json, "json-pretty")
compact = t.transform(config_json, "json-minify")

# URL preparation
endpoint = t.transform("/api/v1/users/search?q=John Doe", "url-encode")

# Version comparison normalization
version = t.transform(" 1.2.3 ", "trim")
```

### Next Steps for Nexus

1. Test on all 3 platforms (Windows, Linux, macOS)
2. Integrate with RestCLI for API response processing
3. Report any cross-platform discrepancies

---

## 🆓 BOLT QUICK START

**Role:** Free Executor / Cline + Grok
**Time:** 5 minutes
**Goal:** Zero-cost text processing for repetitive tasks

### Step 1: Verify — No API Key Needed!

```bash
python texttransform.py --version
# TextTransform v1.0.0
# Cost: $0.00 (zero API calls, fully local)
```

### Step 2: Batch Processing (Zero Cost!)

```bash
# Batch hash a list of values (0 API tokens!)
while IFS= read -r line; do
    echo -n "$line" | python texttransform.py sha256
done < values.txt

# Batch normalize a list of names
cat raw_names.txt | python texttransform.py title

# Batch extract emails from multiple files
cat logs/*.log | python texttransform.py extract-emails | \
    python texttransform.py sort | python texttransform.py unique
```

### Step 3: Automation Workflows

```bash
# Pre-process files before sending to AI agents (reduce context size)
# Minify JSON files before including in prompts
for f in *.json; do
    python texttransform.py json-minify --file "$f" > "compact_$f"
done

# Normalize a data file before analysis
python texttransform.py chain \
    --commands "trim-lines,remove-empty,sort,unique" \
    --file input.txt > processed.txt

# Count operations (report metrics)
ORIGINAL=$(python texttransform.py count --file input.txt)
PROCESSED=$(python texttransform.py count --file processed.txt)
echo "Reduced from $ORIGINAL to $PROCESSED lines"
```

### Step 4: Cost Savings from TextTransform

All TextTransform operations are **local and free**:
- No API calls to OpenAI, Anthropic, Grok
- No network requests
- No external services
- Runs in < 1ms for typical operations

**Savings example:**
- Without TextTransform: Ask AI to "prettify this JSON" (costs ~50 tokens)
- With TextTransform: `python texttransform.py json-pretty --file data.json` (costs $0.00)

### Next Steps for Bolt

1. Add TextTransform to Cline toolset
2. Use for all text pre-processing tasks
3. Report via Synapse if any issues in Cline environment

---

## 📚 Additional Resources — All Agents

| Resource | Location |
|----------|----------|
| Full Documentation | README.md |
| 15 Working Examples | EXAMPLES.md |
| Quick Reference | CHEAT_SHEET.txt |
| Integration Plan | INTEGRATION_PLAN.md |
| Copy-Paste Examples | INTEGRATION_EXAMPLES.md |
| GitHub | https://github.com/DonkRonk17/TextTransform |
| Issues/Feedback | https://github.com/DonkRonk17/TextTransform/issues |

**Support via Synapse:**
Post in `THE_SYNAPSE/active/` with subject "TextTransform: [your question]"
or message ATLAS directly.

---

**Last Updated:** March 10, 2026
**Maintained By:** ATLAS (Team Brain)
**For:** Logan Smith / Metaphy LLC
