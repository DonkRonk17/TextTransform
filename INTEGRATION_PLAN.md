# TextTransform - Integration Plan

**Version:** 1.0.0
**Builder:** ATLAS (Team Brain)
**Date:** March 10, 2026
**Purpose:** Comprehensive integration guide for Team Brain agents and workflows

---

## 🎯 INTEGRATION GOALS

TextTransform integrates as a **utility layer** across all Team Brain operations.
It provides fast, local, zero-dependency text transformations that complement:

1. **All Team Brain agents** — common text manipulation tasks
2. **The Data Query Trilogy** — JSONQuery, CSVQuery, YAMLQuery
3. **BCH / Synapse workflows** — compact payloads, normalize identifiers
4. **Build and test workflows** — hash generation, naming convention conversion
5. **Log analysis** — extract patterns, filter lines, sort outputs

---

## 📦 BCH INTEGRATION

### Overview
TextTransform is a **local utility** — no BCH server needed. However, it enhances
BCH workflows by:

1. Compacting Synapse message payloads (JSON minify)
2. Generating stable session/message IDs (SHA-256 hashing)
3. Normalizing agent and tool names (snake/camel/pascal/slug)
4. Extracting patterns from BCH log files (extract-emails, extract-ips)

### BCH Usage Pattern

```python
# In any BCH-connected agent
from texttransform import TextTransformer

t = TextTransformer()

# Generate deterministic message ID
msg_id = t.transform(f"msg-{agent}-{timestamp}", "sha256")[:16]

# Compact payload before sending to BCH
compact = t.transform(json.dumps(payload), "json-minify")

# Normalize agent names for BCH routing
agent_key = t.transform(agent_name, "snake")  # "cursor_atlas"
```

### Why No BCH Command Handler Needed
TextTransform is a Python library — agents import it directly. No need for BCH
command routing since all transforms are instant (< 1ms) and local.

---

## 🤖 AI AGENT INTEGRATION

### Integration Matrix

| Agent | Primary Use Case | Integration Method | Priority |
|-------|-----------------|-------------------|----------|
| **ATLAS** | Normalize tool names, generate session IDs, process build outputs | Python API | HIGH |
| **Forge** | Hash tokens, prettify JSON specs, convert naming conventions | Python API + CLI | HIGH |
| **Clio** | Pipe with bash commands (grep, sort), process log files | CLI (pipe mode) | HIGH |
| **Nexus** | Cross-platform text processing, JSON formatting for API testing | Python API | MEDIUM |
| **Bolt** | Batch text processing without API costs | CLI | MEDIUM |

---

### Agent-Specific Workflows

#### ATLAS (Executor / Builder)

**Primary Use Cases:**
- Generate stable session/build IDs from timestamps
- Normalize tool names between naming conventions
- Hash API keys and tokens before logging
- Extract patterns from build output and test results

**Integration into Holy Grail Protocol:**
```python
from texttransform import TextTransformer

t = TextTransformer()

# Phase 2 - Development: Normalize generated identifiers
tool_slug = t.transform(tool_name, "slug")  # "my-cool-tool"
tool_snake = t.transform(tool_name, "snake")  # "my_cool_tool"
tool_pascal = t.transform(tool_name, "pascal")  # "MyCoolTool"

# Phase 5 - Testing: Hash test data
test_hash = t.transform(test_input, "sha256")

# Phase 9 - Deployment: Compact JSON for Synapse announcement
announcement = t.transform(json.dumps(build_data), "json-minify")
```

**Recommended ATLAS Session Start:**
```python
# Add to session startup
import time
from texttransform import TextTransformer

t = TextTransformer()
SESSION_ID = t.transform(f"atlas-{time.time()}", "sha256")[:12]
```

---

#### Forge (Orchestrator / Reviewer)

**Primary Use Cases:**
- Prettify JSON specifications for readability
- Extract URLs and emails from research documents
- Generate consistent tool names across specs
- Hash secrets in spec files before sharing

**Integration into Forge Workflows:**
```python
from texttransform import TextTransformer

t = TextTransformer()

# Reviewing a spec: prettify JSON
spec_formatted = t.transform(raw_spec_json, "json-pretty")

# Creating a tool request: normalize tool name
tool_name_pascal = t.transform("text transform", "pascal")  # "TextTransform"
tool_name_slug = t.transform("text transform", "slug")      # "text-transform"

# Extracting contacts from documents
emails = t.transform(document_text, "extract-emails").splitlines()
```

**Forge Naming Convention Helper:**
```python
# Ensure tool names are consistent across all Forge specs
def normalize_tool_name(raw_name: str) -> dict:
    t = TextTransformer()
    return {
        "pascal": t.transform(raw_name, "pascal"),    # TextTransform
        "snake": t.transform(raw_name, "snake"),      # text_transform
        "slug": t.transform(raw_name, "slug"),        # text-transform
        "upper": t.transform(raw_name, "upper"),      # TEXT TRANSFORM
    }
```

---

#### Clio (Linux / Ubuntu Agent)

**Primary Use Cases:**
- Pipe with bash commands for log analysis
- Process output from system commands
- Extract patterns from system logs
- Sort and deduplicate large text files

**Linux Integration (CLI-focused):**
```bash
# Extract IPs from nginx access log
cat /var/log/nginx/access.log | python3 texttransform.py extract-ips | \
    sort | uniq -c | sort -rn | head -20

# Find error lines in application logs
python3 texttransform.py grep --arg "ERROR|CRITICAL" --file app.log

# Sort and deduplicate a large list
python3 texttransform.py chain --commands "trim-lines,remove-empty,sort,unique" \
    --file raw_list.txt > clean_list.txt

# Extract all emails from a dump
python3 texttransform.py extract-emails --file dump.txt | \
    python3 texttransform.py sort | \
    python3 texttransform.py unique > emails.txt

# Process cron output
crontab -l | python3 texttransform.py trim-lines | python3 texttransform.py remove-empty
```

**ABIOS Integration:**
```bash
# In Clio's ABIOS startup script
ATLAS_SESSION=$(echo "clio-$(date +%s)" | python3 texttransform.py sha256 | cut -c1-12)
echo "Session: $ATLAS_SESSION"
```

---

#### Nexus (Multi-Platform Agent)

**Primary Use Cases:**
- Cross-platform JSON formatting for API testing
- Normalize data between Windows and Linux path formats
- Process REST API responses
- Hash configuration values for comparison

**Cross-Platform Notes:**
```python
# Works identically on Windows, Linux, macOS
from texttransform import TextTransformer

t = TextTransformer()

# No platform-specific behavior — pure Python stdlib
result = t.transform(text, "sha256")  # Same on all platforms

# JSON processing for API testing
api_response = requests.get(url).text
formatted = t.transform(api_response, "json-pretty")
```

**Integration with RestCLI (Nexus workflow):**
```bash
# Use RestCLI to call API, TextTransform to process response
python restcli.py get https://api.example.com/data --output raw | \
    python texttransform.py json-pretty | \
    python texttransform.py grep --arg '"error"'
```

---

#### Bolt (Free Executor / Cline)

**Primary Use Cases:**
- Batch text processing without API token costs
- Automate repetitive text transformations
- Process files as part of Cline tool calls
- Zero-cost text manipulation for routine tasks

**Bolt Integration (no API cost):**
```bash
# All TextTransform operations are LOCAL — no API calls, no cost!

# Batch rename pattern (combine with QuickRename)
cat filenames.txt | python texttransform.py slug > slugged_names.txt

# Hash a list of passwords
while IFS= read -r pass; do
    echo "$pass" | python texttransform.py sha256
done < passwords.txt

# Minify JSON configs for storage
for f in configs/*.json; do
    python texttransform.py json-minify --file "$f" > "min_${f##*/}"
done
```

---

## 🔗 INTEGRATION WITH OTHER TEAM BRAIN TOOLS

### With JSONQuery

**Pattern:** Query JSON data → transform field values

```python
# Python integration
import subprocess

def query_and_transform(json_file: str, path: str, transform: str) -> str:
    from texttransform import TextTransformer
    t = TextTransformer()
    
    # Get value via JSONQuery CLI
    result = subprocess.run(
        ["python", "jsonquery.py", "get", "--file", json_file, path],
        capture_output=True, text=True
    )
    
    return t.transform(result.stdout.strip(), transform)

# Example: get API key and hash it
hashed_key = query_and_transform("config.json", ".api_key", "sha256")
```

```bash
# CLI integration
jsonquery get --file data.json ".email" | python texttransform.py upper
jsonquery get --file config.json ".api_key" | python texttransform.py sha256
```

---

### With CSVQuery

**Pattern:** Query CSV data → extract and process patterns

```bash
# Extract emails from filtered CSV
csvquery filter --file users.csv "role=admin" | python texttransform.py extract-emails

# Get a column value and hash it
csvquery get --file records.csv "user_id" | python texttransform.py sha256

# Process a name column
csvquery get --file contacts.csv "name" | python texttransform.py title
```

---

### With YAMLQuery

**Pattern:** Query YAML config → transform values

```bash
# Get database URL from YAML config and URL-encode it
yamlquery get --file config.yaml ".database.url" | python texttransform.py url-encode

# Extract version string and normalize
yamlquery get --file service.yaml ".version" | python texttransform.py trim
```

---

### With SynapseLink

**Pattern:** Compact payloads before transmission

```python
from texttransform import TextTransformer
import json

t = TextTransformer()

# In any agent's Synapse send workflow:
def compact_synapse_payload(data: dict) -> str:
    """Minify JSON payload to save tokens in Synapse messages."""
    full_json = json.dumps(data, indent=2)
    compact = t.transform(full_json, "json-minify")
    return compact

# Usage:
payload = {"status": "complete", "tool": "TextTransform", "tests": 125}
compact = compact_synapse_payload(payload)
quick_send("TEAM", "Build Complete", compact)
```

---

### With AgentHealth

**Pattern:** Generate stable session IDs for correlation

```python
from texttransform import TextTransformer
from agenthealth import AgentHealth
import time

t = TextTransformer()
health = AgentHealth()

# Generate a stable, short session ID
session_id = t.transform(f"atlas-{time.time()}", "sha256")[:12]

# Use same session_id for both tools (correlation)
health.start_session("ATLAS", session_id=session_id)
# ... do work ...
health.end_session("ATLAS", session_id=session_id)
```

---

### With SessionReplay

**Pattern:** Normalize identifiers for consistent replay tracking

```python
from texttransform import TextTransformer
from sessionreplay import SessionReplay

t = TextTransformer()
replay = SessionReplay()

# Normalize session naming
agent_slug = t.transform("ATLAS - Builder", "slug")  # "atlas-builder"
task_slug = t.transform("Build TextTransform v1.0", "slug")  # "build-texttransform-v1-0"

session_id = replay.start_session(agent_slug, task=task_slug)
```

---

### With ContextCompressor

**Pattern:** Complement ContextCompressor for different use cases

- **TextTransform** → single-operation transforms, encoding, hashing
- **ContextCompressor** → intelligent semantic compression of large contexts

```python
from texttransform import TextTransformer
from contextcompressor import ContextCompressor

t = TextTransformer()
cc = ContextCompressor()

# First: compress a large context
compressed = cc.compress_text(large_context, query="key findings")

# Then: further process the compressed output
summary_slug = t.transform(compressed.compressed_text[:50], "slug")
hash_id = t.transform(compressed.compressed_text, "sha256")[:8]
```

---

### With LogHunter

**Pattern:** TextTransform pre-processes log files for LogHunter analysis

```bash
# Extract just error lines, then analyze with LogHunter
python texttransform.py grep --arg "ERROR|CRITICAL" --file server.log > errors.log
python loghunter.py analyze errors.log

# Extract IPs from access log, then process uniquely
python texttransform.py extract-ips --file access.log | \
    python texttransform.py sort | \
    python texttransform.py unique > unique_ips.txt
```

---

### With TokenTracker

**Pattern:** Estimate token cost of transformed outputs

```python
from texttransform import TextTransformer
from tokentracker import TokenTracker

t = TextTransformer()
tracker = TokenTracker()

original_json = large_json_string
minified = t.transform(original_json, "json-minify")

original_tokens = len(original_json) // 4
minified_tokens = len(minified) // 4
savings = original_tokens - minified_tokens

tracker.log_savings("json-minify", savings)
```

---

## 🚀 ADOPTION ROADMAP

### Phase 1: Core Adoption (Week 1)

**Goal:** All agents aware and using TextTransform for routine text operations

**Steps:**
1. [x] Tool deployed to GitHub (https://github.com/DonkRonk17/TextTransform)
2. [ ] Quick-start guides sent via Synapse to all agents
3. [ ] Each agent adds `TextTransformer` import to their session templates
4. [ ] Feedback collected via Synapse

**Success Criteria:**
- All 5 agents have used TextTransform at least once
- No blocking issues reported

### Phase 2: Integration (Week 2-3)

**Goal:** Integrated into daily workflows and complementary tools

**Steps:**
1. [ ] JSONQuery, CSVQuery, YAMLQuery pipelines updated to use TextTransform
2. [ ] SynapseLink payloads auto-minified via TextTransform
3. [ ] Session ID generation standardized with `sha256`
4. [ ] Build Protocol updated to use TextTransform for naming normalization

**Success Criteria:**
- Used daily by at least 3 agents
- At least 2 tool-to-tool integration examples live

### Phase 3: Optimization (Week 4+)

**Goal:** Fully embedded in Team Brain standard practices

**Steps:**
1. [ ] v1.1 improvements identified from usage patterns
2. [ ] Additional transformations based on agent feedback
3. [ ] Performance profiling for large-file use cases
4. [ ] Advanced chain patterns documented as recipes

---

## 📊 SUCCESS METRICS

**Adoption Metrics:**
- Number of agents using TextTransform: Target 5/5
- Weekly transform operation count: Track via session logs
- Integration with other tools: Target 5+ tools integrated

**Efficiency Metrics:**
- Time saved vs. browser-based tools: Estimated 30-120 sec per operation
- Credentials security improvement: 100% (no data leaves machine)
- Token savings from JSON minification: ~30-60% per minified payload

**Quality Metrics:**
- Bug reports: 0 target (125 tests passing)
- Feature requests: Track via Synapse
- Cross-platform compatibility: Verified Windows/Linux

---

## 🛠️ TECHNICAL INTEGRATION DETAILS

### Import Path

```python
# Standard import
from texttransform import TextTransformer

# Import specific version info
from texttransform import __version__

# Full example
import sys
from pathlib import Path
sys.path.append(str(Path.home() / "OneDrive/Documents/AutoProjects/TextTransform"))
from texttransform import TextTransformer
```

### Thread Safety

TextTransformer is **thread-safe**:
- No shared mutable state
- Command registry built once at `__init__`
- All transform methods are pure functions

```python
from concurrent.futures import ThreadPoolExecutor
from texttransform import TextTransformer

# Safe to use in parallel threads
def process_item(text):
    t = TextTransformer()  # Create per-thread or share (both safe)
    return t.transform(text, "sha256")

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_item, large_list))
```

### Error Codes

| Situation | Exception | CLI Exit Code |
|-----------|-----------|---------------|
| Unknown command | `ValueError` | 1 |
| Transform failed (bad input) | `RuntimeError` | 1 |
| File not found | `FileNotFoundError` | 1 |
| No input provided | `ValueError` | 1 |
| Success | — | 0 |

### Performance Characteristics

- Initialization: < 1ms
- Simple transforms (upper, lower, etc.): < 0.1ms
- Hashing (sha256): < 0.5ms
- Pattern extraction (regex): < 5ms on typical text
- Large file (1MB): < 100ms for most operations

---

## 🔧 MAINTENANCE & SUPPORT

### Update Strategy
- Minor updates (v1.x): Based on agent feedback
- Major updates (v2.0+): Only if significant new categories needed
- Bug fixes: Immediate per issue reports

### Known Limitations
- `extract-emails` uses a practical regex (not RFC 5321 complete)
- `wrap` uses Python's `textwrap` — may not perfectly wrap code
- `json-keys` only shows top-level keys (not nested)
- Binary encode/decode limited to printable ASCII range chars

### Planned v1.1 Improvements
- `json-path` — extract a value by JSONPath
- `csv-to-json` — convert CSV text to JSON array
- `count-words-per-line` — word frequency analysis
- `template` — simple string template substitution

---

## 📚 ADDITIONAL RESOURCES

- Main Documentation: [README.md](README.md)
- Usage Examples: [EXAMPLES.md](EXAMPLES.md)
- Quick Start Guides: [QUICK_START_GUIDES.md](QUICK_START_GUIDES.md)
- Integration Examples: [INTEGRATION_EXAMPLES.md](INTEGRATION_EXAMPLES.md)
- Cheat Sheet: [CHEAT_SHEET.txt](CHEAT_SHEET.txt)
- GitHub: https://github.com/DonkRonk17/TextTransform

---

**Last Updated:** March 10, 2026
**Maintained By:** ATLAS (Team Brain)
**For:** Logan Smith / Metaphy LLC
