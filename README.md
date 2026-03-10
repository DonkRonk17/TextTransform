# 🔧 TextTransform

**Universal Text Transformation & Encoding Toolkit for Developers**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-green.svg)](https://python.org)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)](#installation)
[![Tests: 125/125](https://img.shields.io/badge/Tests-125%2F125%20passing-success.svg)](#testing)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-blue.svg)](#)

> **64 text transformations from the command line — encode, decode, hash, convert, extract, and format text instantly. Zero dependencies. Pipe-friendly. Works everywhere.**

---

## 📖 Table of Contents

- [The Problem](#the-problem)
- [The Solution](#the-solution)
- [Features](#features)
- [Quick Start](#quick-start)
- [All 64 Transformations](#all-64-transformations)
- [Usage Guide](#usage-guide)
  - [Basic Transformations](#basic-transformations)
  - [Chain Mode](#chain-mode)
  - [Pipe Mode](#pipe-mode)
  - [File Input](#file-input)
  - [Info/Stats Mode](#infostats-mode)
  - [List All Commands](#list-all-commands)
- [Transformation Reference](#transformation-reference)
  - [Encoding & Decoding](#encoding--decoding)
  - [Hashing](#hashing)
  - [Case Conversion](#case-conversion)
  - [Line Operations](#line-operations)
  - [Text Formatting](#text-formatting)
  - [Escape & Unescape](#escape--unescape)
  - [JSON Operations](#json-operations)
  - [Extract Patterns](#extract-patterns)
  - [Miscellaneous](#miscellaneous)
- [Python API](#python-api)
- [Real-World Use Cases](#real-world-use-cases)
- [Integration with Team Brain Tools](#integration-with-team-brain-tools)
- [How It Works](#how-it-works)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Credits](#credits)

---

## 🚨 The Problem

Developers constantly need to transform text: encode a password for an API, prettify JSON from a log, convert a class name to snake_case, extract emails from a dump, hash a string for a database key.

The current workflow:
- Open a browser and search for "base64 encode online"
- Copy-paste text into a sketchy website
- Hope it doesn't log your secrets
- Or install a heavy tool like CyberChef
- Or write a one-off Python snippet and forget it tomorrow

**Result:**
- Security risk (pasting credentials into online encoders)
- Lost productivity (30 seconds to 5 minutes per transformation)
- No pipe support (can't chain with other CLI tools)
- No repeatability (no audit trail, no scripting)

---

## ✅ The Solution

TextTransform is a **single Python file** with **zero dependencies** that brings 64 text transformations to your terminal instantly.

```bash
# Encode a token
texttransform base64-encode --text "my-secret-key"

# Hash a password
texttransform sha256 --text "password123"

# Convert naming convention
texttransform snake --text "MyApiEndpointHandler"

# Extract emails from a log
texttransform extract-emails --file server.log

# Chain transforms
texttransform chain --commands "trim,lower,slug" --text "  My Page Title  "

# Pipe-friendly
cat api_response.json | texttransform json-pretty
```

**Real Impact:**
- 0 browser tabs opened for text transformation
- 0 credentials pasted into online tools
- Full pipe support — integrates with any CLI workflow
- All output deterministic and scriptable

---

## ✨ Features

- **64 Transformations** — encoding, hashing, case, lines, format, extract, JSON, misc
- **Zero Dependencies** — Python stdlib only (`base64`, `hashlib`, `html`, `urllib`, `re`, `json`)
- **Pipe Friendly** — reads from stdin, writes to stdout. Chains with `|`
- **Chain Mode** — apply multiple transforms in one command: `trim,lower,slug`
- **File Input** — `--file path/to/file.txt` for large inputs
- **Info/Stats** — analyze any text: character count, word count, hashes, patterns found
- **Cross-Platform** — Windows, Linux, macOS — works identically
- **No Setup** — single file, `python texttransform.py` runs immediately
- **Safe** — nothing leaves your machine, no network calls, no logging
- **125 Tests** — 100% passing, thoroughly validated

---

## 🚀 Quick Start

### Install (No pip required)

```bash
# Option 1: Clone and run directly
git clone https://github.com/DonkRonk17/TextTransform.git
cd TextTransform
python texttransform.py --help

# Option 2: pip install (installs 'texttransform' CLI command)
pip install -e .

# Option 3: Download single file
curl -O https://raw.githubusercontent.com/DonkRonk17/TextTransform/main/texttransform.py
python texttransform.py --help
```

### First 5 Commands (2 minutes)

```bash
# 1. Encode a string to Base64
python texttransform.py base64-encode --text "hello world"
# Output: aGVsbG8gd29ybGQ=

# 2. Hash a string with SHA-256
python texttransform.py sha256 --text "my password"
# Output: 89e01536ac207279409d4de1e5253e01ea85473516abb60afe7b1fe0a56c198d

# 3. Convert camelCase to snake_case
python texttransform.py snake --text "MyApiHandler"
# Output: my_api_handler

# 4. Prettify JSON
python texttransform.py json-pretty --text '{"name":"John","age":30}'
# Output:
# {
#   "name": "John",
#   "age": 30
# }

# 5. Chain: trim + lowercase + slug
python texttransform.py chain --commands "trim,lower,slug" --text "  Hello World!  "
# Output: hello-world
```

That's it — you're ready to go!

---

## 📋 All 64 Transformations

```
Encoding:      base64-encode  base64-decode  hex-encode  hex-decode
               url-encode     url-decode     html-encode html-decode
               binary-encode  binary-decode

Hashing:       md5  sha1  sha256  sha512

Case:          upper  lower  title  swapcase
               camel  snake  kebab  pascal  slug

Lines:         sort  sort-reverse  unique  reverse  count  number
               grep  grep-v  head  tail  trim-lines  remove-empty

Format:        trim  squeeze  wrap  indent  dedent
               truncate  pad-left  pad-right

Escape:        json-escape  json-unescape
               backslash-escape  backslash-unescape

JSON:          json-pretty  json-minify  json-keys

Extract:       extract-emails  extract-urls  extract-ips  extract-digits

Misc:          rot13  reverse-text  repeat  length  words  chars
               lines-count  remove-punct  remove-digits  remove-whitespace
```

List them in your terminal: `texttransform list`  
Get a flat list for scripting: `texttransform list --flat`

---

## 📘 Usage Guide

### Basic Transformations

Every transformation follows the same pattern:

```bash
texttransform COMMAND --text "input text"
texttransform COMMAND --file path/to/file.txt
echo "input" | texttransform COMMAND
```

**Examples:**

```bash
# Case conversion
texttransform upper --text "hello world"
# HELLO WORLD

texttransform title --text "the quick brown fox"
# The Quick Brown Fox

texttransform camel --text "my_function_name"
# myFunctionName

# Encoding
texttransform base64-encode --text "user:password"
# dXNlcjpwYXNzd29yZA==

texttransform url-encode --text "search query & filters"
# search%20query%20%26%20filters

texttransform hex-encode --text "hello"
# 68656c6c6f

# Hashing
texttransform sha256 --text "my-api-key"
# [64-char hex string]

texttransform md5 --text "checksum-this"
# [32-char hex string]
```

### Chain Mode

Apply multiple transformations in sequence with a single command:

```bash
texttransform chain --commands "TRANSFORM1,TRANSFORM2,TRANSFORM3" --text "input"
```

Transforms are applied left to right. Use `:ARG` for parameterized transforms:

```bash
# Normalize user input for a URL slug
texttransform chain --commands "trim,lower,slug" --text "  Blog Post Title!  "
# blog-post-title

# Extract and sort emails from text
texttransform chain --commands "extract-emails,sort" --text "$(cat contacts.txt)"

# Hash a password after trimming whitespace
texttransform chain --commands "trim,sha256" --text "  mypassword  "

# Encode then reverse (academic example)
texttransform chain --commands "base64-encode,reverse-text" --text "hello"

# Prettify then extract JSON keys
cat data.json | texttransform chain --commands "json-pretty"

# Line processing pipeline
texttransform chain --commands "trim-lines,remove-empty,sort,unique" --file messy.txt

# Head with numbering (show first 10 lines numbered)
texttransform chain --commands "head:10,number" --file large.log
```

### Pipe Mode

TextTransform reads from stdin when no `--text` or `--file` is provided:

```bash
# Prettify API response
curl https://api.example.com/data | texttransform json-pretty

# Extract all emails from a log file
cat server.log | texttransform extract-emails

# Sort and deduplicate a list
cat names.txt | texttransform sort | texttransform unique

# Hash a file's first line
head -1 config.txt | texttransform sha256

# Chain with system commands
ls -la | texttransform grep --arg ".py"

# Count words in a document
cat README.md | texttransform words
```

### File Input

```bash
# Transform a file directly
texttransform upper --file README.md

# Process a JSON file
texttransform json-pretty --file raw_data.json

# Extract all URLs from HTML
texttransform extract-urls --file index.html

# Count lines in a log
texttransform count --file server.log

# Sort a word list file
texttransform sort --file wordlist.txt
```

### Info/Stats Mode

Analyze any text to get comprehensive statistics:

```bash
texttransform info --text "The quick brown fox jumps over the lazy dog"
```

Output:
```
TextTransform - Text Analysis
========================================
  Characters (total):    43
  Characters (no space): 35
  Words:                 9
  Lines:                 1
  Paragraphs:            1
  Unique words:          9
  Avg word length:       3.9
  Avg line length:       43.0

  Encoding hashes:
    MD5:    9e107d9d372bb6826bd81d3542a419d8
    SHA256: d7a8fbb307d7809469ca9abcb0082e4f8d5651e46d3cdb762d02d0bf37c9e592
```

For text with emails, URLs, or IPs, `info` also reports counts:

```bash
texttransform info --file server.log
# Shows: "Emails found: 5", "URLs found: 23", "IPs found: 12"
```

### List All Commands

```bash
# Formatted list by category
texttransform list

# Flat list (for scripting, grep, etc.)
texttransform list --flat

# Filter categories
texttransform list --flat | grep "extract"
```

---

## 📖 Transformation Reference

### Encoding & Decoding

| Command | Input | Output | Example |
|---------|-------|--------|---------|
| `base64-encode` | Any text | Base64 string | `hello` → `aGVsbG8=` |
| `base64-decode` | Base64 string | Original text | `aGVsbG8=` → `hello` |
| `hex-encode` | Any text | Hex string | `hello` → `68656c6c6f` |
| `hex-decode` | Hex string | Original text | `68656c6c6f` → `hello` |
| `url-encode` | URL text | Percent-encoded | `a b&c` → `a%20b%26c` |
| `url-decode` | Percent-encoded | Original text | `a%20b` → `a b` |
| `html-encode` | HTML text | Entity-encoded | `<b>` → `&lt;b&gt;` |
| `html-decode` | Entity-encoded | Original text | `&lt;b&gt;` → `<b>` |
| `binary-encode` | Any text | Binary bits | `A` → `01000001` |
| `binary-decode` | Binary bits | Original text | `01000001` → `A` |

### Hashing

> Hashes are one-way (irreversible). Same input always produces same hash.

| Command | Hash Length | Use Case |
|---------|-------------|----------|
| `md5` | 32 hex chars | File checksums, quick ID (not for passwords) |
| `sha1` | 40 hex chars | Legacy compatibility |
| `sha256` | 64 hex chars | General-purpose, API keys, tokens |
| `sha512` | 128 hex chars | Maximum security, file integrity |

### Case Conversion

| Command | Example Input | Example Output |
|---------|---------------|----------------|
| `upper` | `hello world` | `HELLO WORLD` |
| `lower` | `HELLO WORLD` | `hello world` |
| `title` | `hello world` | `Hello World` |
| `swapcase` | `Hello World` | `hELLO wORLD` |
| `camel` | `my_var_name` | `myVarName` |
| `snake` | `MyVarName` | `my_var_name` |
| `kebab` | `my_var_name` | `my-var-name` |
| `pascal` | `my_var_name` | `MyVarName` |
| `slug` | `Hello World!` | `hello-world` |

### Line Operations

| Command | `--arg` | Description |
|---------|---------|-------------|
| `sort` | — | Sort lines alphabetically (A-Z) |
| `sort-reverse` | — | Sort lines reverse alphabetically (Z-A) |
| `unique` | — | Remove duplicate lines (preserves order) |
| `reverse` | — | Reverse the order of lines |
| `count` | — | Count number of lines |
| `number` | — | Prefix each line with its number |
| `grep` | `PATTERN` | Keep only lines matching regex pattern |
| `grep-v` | `PATTERN` | Keep only lines NOT matching pattern |
| `head` | `N` (default 10) | Keep first N lines |
| `tail` | `N` (default 10) | Keep last N lines |
| `trim-lines` | — | Strip leading/trailing whitespace from each line |
| `remove-empty` | — | Remove blank lines |

### Text Formatting

| Command | `--arg` | Description |
|---------|---------|-------------|
| `trim` | — | Remove leading and trailing whitespace |
| `squeeze` | — | Collapse multiple spaces into one |
| `wrap` | `WIDTH` (default 80) | Wrap text at word boundaries |
| `indent` | `PREFIX` (default 4 spaces) | Indent all lines with prefix |
| `dedent` | — | Remove common leading whitespace |
| `truncate` | `N` (default 100) | Truncate to N chars, append `...` |
| `pad-left` | `N` (default 10) | Right-justify text in N-char field |
| `pad-right` | `N` (default 10) | Left-justify text in N-char field |

### Escape & Unescape

| Command | Description | Example |
|---------|-------------|---------|
| `json-escape` | Escape special chars for JSON strings | `say "hi"` → `say \"hi\"` |
| `json-unescape` | Unescape JSON-escaped string | `say \"hi\"` → `say "hi"` |
| `backslash-escape` | Escape `\n`, `\t`, `\\` | `line1\nline2` → `line1\\nline2` |
| `backslash-unescape` | Unescape backslash sequences | `line1\\nline2` → `line1\nline2` |

### JSON Operations

| Command | Description |
|---------|-------------|
| `json-pretty` | Format JSON with 2-space indent |
| `json-minify` | Remove all whitespace from JSON |
| `json-keys` | List all keys (sorted) from JSON object or array |

### Extract Patterns

| Command | Description |
|---------|-------------|
| `extract-emails` | Find all email addresses (one per line) |
| `extract-urls` | Find all http/https URLs (one per line) |
| `extract-ips` | Find all IPv4 addresses (one per line) |
| `extract-digits` | Find all number sequences (one per line) |

### Miscellaneous

| Command | `--arg` | Description |
|---------|---------|-------------|
| `rot13` | — | ROT-13 cipher (own inverse) |
| `reverse-text` | — | Reverse all characters in the string |
| `repeat` | `N` (default 2) | Repeat text N times |
| `length` | — | Character count (including spaces) |
| `words` | — | Word count |
| `chars` | — | Character count (no spaces) |
| `lines-count` | — | Line count |
| `slug` | — | URL-safe slug (lowercase + hyphens) |
| `remove-punct` | — | Remove all punctuation characters |
| `remove-digits` | — | Remove all digit characters |
| `remove-whitespace` | — | Remove all whitespace |

---

## 🐍 Python API

TextTransform can be imported and used directly in Python code:

```python
from texttransform import TextTransformer

t = TextTransformer()

# Single transformation
t.transform("hello world", "upper")
# "HELLO WORLD"

t.transform("MyApiHandler", "snake")
# "my_api_handler"

t.transform("hello", "base64-encode")
# "aGVsbG8="

t.transform("password123", "sha256")
# "ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f"

# Chain transforms manually
text = "  Hello World!  "
text = t.transform(text, "trim")
text = t.transform(text, "lower")
text = t.transform(text, "slug")
# "hello-world"

# Extract from text
emails = t.transform(log_content, "extract-emails")
for email in emails.splitlines():
    process_email(email)

# Get all available commands
commands = t.commands  # sorted list of 64 command names

# Error handling
try:
    result = t.transform(user_input, "base64-decode")
except RuntimeError as e:
    print(f"Decode failed: {e}")
except ValueError as e:
    print(f"Unknown command: {e}")
```

---

## 🌍 Real-World Use Cases

### Use Case 1: API Development

```bash
# Encode Basic Auth credentials
echo -n "username:password" | texttransform base64-encode

# URL-encode query parameters
texttransform url-encode --text "filter=status:active AND created>2026-01-01"

# Decode JWT payload (second part)
echo "eyJ1c2VyIjoibG9nYW4ifQ" | texttransform base64-decode

# Generate quick token hash
texttransform sha256 --text "$(date +%s%N)"
```

### Use Case 2: Log Analysis

```bash
# Extract all IPs from nginx access log
texttransform extract-ips --file /var/log/nginx/access.log | sort | uniq -c | sort -rn

# Find error lines
cat app.log | texttransform grep --arg "ERROR|CRITICAL"

# Get last 50 lines
texttransform tail --arg 50 --file server.log

# Count log entries per level
cat app.log | texttransform grep --arg "^2026" | texttransform count
```

### Use Case 3: Code Refactoring

```bash
# Convert all class names in a list to snake_case
cat class_names.txt | texttransform snake

# Generate URL slugs from blog titles
texttransform chain --commands "trim,lower,slug" --text "My Amazing Blog Post!"

# Convert JSON keys to camelCase (list them first)
cat config.json | texttransform json-keys
```

### Use Case 4: Data Cleaning

```bash
# Clean up a messy CSV column: trim + squeeze + lower
cat dirty_emails.txt | texttransform trim-lines | texttransform squeeze | texttransform lower

# Remove duplicate entries
cat list.txt | texttransform sort | texttransform unique

# Extract just the numbers from a file
texttransform extract-digits --file invoice.txt

# Strip HTML entities
cat html_content.txt | texttransform html-decode
```

### Use Case 5: Security Work

```bash
# Hash passwords for comparison (never store plain text)
texttransform sha256 --text "candidate-password"

# Encode binary data safely
cat binary.bin | texttransform base64-encode

# Check what a base64 blob says
echo "dXNlcjpwYXNzd29yZA==" | texttransform base64-decode

# Encode special chars for safe storage
texttransform json-escape --text 'Message with "quotes" and \backslashes\'
```

### Use Case 6: AI Agent Workflows

```python
from texttransform import TextTransformer

t = TextTransformer()

# Normalize agent names for file paths
agent_name = "  ATLAS - Builder  "
safe_name = t.transform(t.transform(agent_name, "trim"), "slug")
# "atlas-builder"

# Hash session IDs
import time
session_id = t.transform(str(time.time()), "sha256")[:16]

# Extract emails from BCH messages
emails = t.transform(synapse_message, "extract-emails")
notify_list = emails.splitlines()

# Minify JSON before Synapse transmission (save tokens)
compact_payload = t.transform(json_data, "json-minify")
```

---

## 🔗 Integration with Team Brain Tools

### With JSONQuery / CSVQuery / YAMLQuery

TextTransform is the **text layer** for the data query trilogy:

```bash
# Get JSON field, then hash it
jsonquery get --file data.json ".api_key" | texttransform sha256

# Query CSV, then extract emails from results
csvquery filter --file users.csv "role=admin" | texttransform extract-emails

# Minify YAML output for compact storage
yamlquery get --file config.yaml ".services" | texttransform json-minify
```

### With SynapseLink

```python
from texttransform import TextTransformer

t = TextTransformer()

# Compact message before sending (save tokens in Synapse)
message = large_report_text
compact = t.transform(message, "truncate", "500")
# Then send compact via SynapseLink
```

### With AgentHealth / SessionReplay

```python
from texttransform import TextTransformer

t = TextTransformer()

# Generate stable session IDs
session_id = t.transform(f"{agent_name}-{timestamp}", "sha256")[:12]

# Normalize agent names for consistent logging
agent_key = t.transform(agent_name, "snake")  # "atlas_builder"
```

### With ContextCompressor

TextTransform complements ContextCompressor: use TextTransform for quick single-operation transforms, ContextCompressor for intelligent semantic compression of large contexts.

---

## ⚙️ How It Works

TextTransform uses a **command registry pattern** — all 64 transformations are registered as callable methods in a dictionary, keyed by command name. This provides:

1. **O(1) command lookup** — no if/else chains, direct dict access
2. **Extensible design** — add new transforms by adding to the registry
3. **Consistent interface** — every transform takes `(text: str, arg: Optional[str]) -> str`

```python
# Simplified architecture
class TextTransformer:
    def __init__(self):
        self._commands = {
            "upper": lambda t, _: t.upper(),
            "sha256": lambda t, _: hashlib.sha256(t.encode()).hexdigest(),
            # ... 62 more ...
        }

    def transform(self, text, command, arg=None):
        return self._commands[command](text, arg)
```

**Input priority:** `--text` arg > `--file` arg > stdin pipe

**Error strategy:** All transform errors are wrapped in `RuntimeError` with descriptive messages. CLI returns exit code 1 on error (scriptable).

**Unicode:** Full UTF-8 support throughout. Windows console reconfigured to UTF-8 at startup.

---

## 🧪 Testing

```bash
# Run full test suite
python test_texttransform.py

# Expected output:
# TESTING: TextTransform v1.0.0
# ==============================
# [125 tests listed]
# RESULTS: 125 tests
# [OK] Passed: 125
```

Test coverage:
- All 64 transformations tested individually
- Roundtrip tests for encode/decode pairs
- Edge cases: empty strings, single chars, very large input, unicode
- Error conditions: invalid base64, bad JSON, bad hex, unknown commands
- CLI integration: all subcommands via `sys.argv` patching
- Input modes: `--text`, `--file`, stdin

---

## 🔧 Troubleshooting

**`UnicodeDecodeError` on Windows:**

```powershell
# Set PowerShell to UTF-8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
python texttransform.py base64-decode --text "..."
```

**`RuntimeError: Transform 'base64-decode' failed`:**

```bash
# Ensure the input is valid Base64 (no extra spaces, newlines)
# Use --text with the raw base64 string
texttransform base64-decode --text "aGVsbG8="  # correct
texttransform base64-decode --text "aGVsbG8= extra"  # wrong - spaces after
```

**`RuntimeError: Transform 'json-pretty' failed`:**

```bash
# Validate your JSON first
texttransform json-pretty --text '{"key": "value"}'  # valid
texttransform json-pretty --text '{key: value}'      # invalid - no quotes on key
```

**Grep returns empty output:**

```bash
# grep is case-sensitive by default
texttransform grep --arg "error" --file log.txt     # finds lowercase "error"
texttransform grep --arg "(?i)error" --file log.txt  # case-insensitive with regex flag
```

**`ValueError: No input provided`:**

```bash
# Always provide input via --text, --file, or stdin
echo "hello" | texttransform upper          # stdin
texttransform upper --text "hello"          # direct text
texttransform upper --file input.txt        # file
```

---

## 🤝 Contributing

Contributions welcome! To add a new transformation:

1. Add a method to `TextTransformer` following the signature:
   ```python
   def _my_transform(self, text: str, arg: Optional[str]) -> str:
       """Transform description."""
       return transformed_text
   ```

2. Register it in `_build_command_map()`:
   ```python
   "my-transform": self._my_transform,
   ```

3. Add tests to `test_texttransform.py`

4. Document it in the README

**Code standards:**
- Zero external dependencies (stdlib only)
- Type hints on all public methods
- Docstrings on all public methods
- 100% tests passing before PR

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 📝 Credits

**Built by:** ATLAS (Team Brain)
**For:** Logan Smith / Metaphy LLC
**Requested by:** Self-initiated (Creative Tool — Priority 3)
**Why:** Developers and AI agents constantly need text transformations but have no safe, offline, pipe-friendly CLI tool. Online encoders leak credentials. TextTransform keeps everything local.
**Part of:** Beacon HQ / Team Brain Ecosystem
**Date:** March 10, 2026
**Tool #:** 98 in the Team Brain arsenal

**Special Thanks:**
- Logan Smith for the vision of a zero-dependency tool ecosystem
- Forge for the START_HERE.md framework that ensures quality
- The Team Brain collective for inspiration and use cases

---

*TextTransform — 64 transformations, zero dependencies, infinite utility.*

**GitHub:** https://github.com/DonkRonk17/TextTransform
