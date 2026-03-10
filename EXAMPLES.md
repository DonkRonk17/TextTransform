# TextTransform - Usage Examples

**Version:** 1.0.0 | **64 Transformations** | **Zero Dependencies**

Quick navigation:
- [Example 1: Basic Case Conversion](#example-1-basic-case-conversion)
- [Example 2: Encode and Decode](#example-2-encode-and-decode)
- [Example 3: Hashing Strings](#example-3-hashing-strings)
- [Example 4: Line Operations](#example-4-line-operations)
- [Example 5: Pipe Mode](#example-5-pipe-mode)
- [Example 6: Chain Transforms](#example-6-chain-transforms)
- [Example 7: JSON Operations](#example-7-json-operations)
- [Example 8: Pattern Extraction](#example-8-pattern-extraction)
- [Example 9: Text Formatting](#example-9-text-formatting)
- [Example 10: File Input](#example-10-file-input)
- [Example 11: Info/Stats Analysis](#example-11-infostats-analysis)
- [Example 12: Real-World API Workflow](#example-12-real-world-api-workflow)
- [Example 13: Python API Usage](#example-13-python-api-usage)
- [Example 14: Error Handling](#example-14-error-handling)
- [Example 15: AI Agent Integration](#example-15-ai-agent-integration)

---

## Example 1: Basic Case Conversion

**Scenario:** You're a developer working on a new API. You have class names, database column names, and URL path segments that need consistent naming conventions.

**Steps:**

```bash
# Convert class name to URL slug
python texttransform.py snake --text "MyUserProfileHandler"
# Output: my_user_profile_handler

# Convert database column to camelCase for JSON
python texttransform.py camel --text "user_profile_id"
# Output: userProfileId

# Convert to PascalCase for a class name
python texttransform.py pascal --text "my_service_handler"
# Output: MyServiceHandler

# Convert to kebab-case for URL paths
python texttransform.py kebab --text "User Profile Settings"
# Output: user-profile-settings

# URL-safe slug for SEO
python texttransform.py slug --text "  My Blog Post: Top 10 Tips!  "
# Output: my-blog-post-top-10-tips
```

**What You Learned:**
- `snake`, `camel`, `pascal`, `kebab`, `slug` convert between naming conventions
- Each handles spaces, underscores, hyphens, and mixed case input
- `slug` also strips leading/trailing whitespace and special characters

---

## Example 2: Encode and Decode

**Scenario:** You're working with APIs that use Base64 auth tokens, URL-encoded parameters, and HTML-encoded text in responses.

**Steps:**

```bash
# Encode HTTP Basic Auth credentials
python texttransform.py base64-encode --text "myuser:mypassword"
# Output: bXl1c2VyOm15cGFzc3dvcmQ=

# Decode a Base64 blob from an API response
python texttransform.py base64-decode --text "SGVsbG8sIFdvcmxkIQ=="
# Output: Hello, World!

# URL-encode a query parameter
python texttransform.py url-encode --text "category=Tech & Science"
# Output: category%3DTech%20%26%20Science

# URL-decode a parameter from a request log
python texttransform.py url-decode --text "name=John%20Doe&city=New%20York"
# Output: name=John Doe&city=New York

# Encode binary data as hex
python texttransform.py hex-encode --text "ATLAS"
# Output: 41544c4153

# Decode hex string
python texttransform.py hex-decode --text "41544c4153"
# Output: ATLAS

# Escape HTML entities in user input (prevent XSS)
python texttransform.py html-encode --text '<script>alert("xss")</script>'
# Output: &lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;
```

**Expected Output:** All encode/decode pairs are exact inverses of each other.

**What You Learned:**
- `base64-encode`/`base64-decode` handle padding automatically
- `url-encode` is safe for query params and form data
- `hex-encode`/`hex-decode` work byte-by-byte on UTF-8

---

## Example 3: Hashing Strings

**Scenario:** You need to generate consistent identifiers, verify data integrity, and store credential hashes (never store plain passwords!).

**Steps:**

```bash
# MD5 for a quick checksum (not for passwords)
python texttransform.py md5 --text "hello world"
# Output: 5eb63bbbe01eeed093cb22bb8f5acdc3

# SHA-1 (legacy systems compatibility)
python texttransform.py sha1 --text "hello world"
# Output: 2aae6c69c6bcfe1ee8b3a2740f1bfd3a8d4d6dfb

# SHA-256 for secure hashing (API tokens, passwords)
python texttransform.py sha256 --text "my-api-secret-key"
# Output: [64-char hex] - deterministic, same every time

# SHA-512 for maximum security
python texttransform.py sha512 --text "critical-data"
# Output: [128-char hex]

# Generate a session ID hash
python texttransform.py sha256 --text "atlas-session-2026-03-10-12:00:00"
# Output: [unique 64-char session hash]

# Verify a known hash
EXPECTED="5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"
ACTUAL=$(python texttransform.py sha256 --text "password")
if [ "$EXPECTED" = "$ACTUAL" ]; then echo "MATCH"; fi
```

**What You Learned:**
- Hashes are deterministic — same input always produces same output
- MD5/SHA-1 are NOT for password storage (use SHA-256 + salt minimum)
- SHA-256 is the sweet spot for most uses
- All hash commands output lowercase hex only

---

## Example 4: Line Operations

**Scenario:** You have a large log file and need to sort, filter, deduplicate, and count lines.

**Steps:**

```bash
# Sample input (save as sample.txt):
# banana
# apple
# cherry
# apple
# date
# banana

# Sort alphabetically
python texttransform.py sort --file sample.txt
# Output:
# apple
# apple
# banana
# banana
# cherry
# date

# Sort and remove duplicates
python texttransform.py unique --file sample.txt
# Output (preserves first occurrence order):
# banana
# apple
# cherry
# date

# Count lines
python texttransform.py count --file sample.txt
# Output: 6

# Show first 3 lines
python texttransform.py head --arg 3 --file sample.txt
# Output: banana, apple, cherry

# Show last 2 lines
python texttransform.py tail --arg 2 --file sample.txt
# Output: date, banana

# Grep for lines starting with 'a'
python texttransform.py grep --arg "^a" --file sample.txt
# Output: apple, apple

# Exclude lines matching 'apple'
python texttransform.py grep-v --arg "apple" --file sample.txt
# Output: banana, cherry, date, banana

# Number the lines
python texttransform.py number --file sample.txt
# Output:
# 1  banana
# 2  apple
# ...
```

**What You Learned:**
- Line operations work on any multi-line text
- `grep` uses Python regex (full regex support: `^`, `$`, `.*`, `(?i)` etc.)
- `unique` preserves insertion order (unlike UNIX `uniq` which requires sorted input)
- `count` returns just the number (great for piping)

---

## Example 5: Pipe Mode

**Scenario:** You want to integrate TextTransform into shell pipelines with other tools.

**Steps:**

```bash
# Prettify API response
curl -s https://api.github.com/users/DonkRonk17 | python texttransform.py json-pretty

# Extract emails from a log
cat /var/log/mail.log | python texttransform.py extract-emails | sort | uniq

# Count Python files in a directory listing
ls -la | python texttransform.py grep --arg "\.py$" | python texttransform.py count

# Hash each line of a file (piped)
cat api_keys.txt | while read line; do
    echo "$line" | python texttransform.py sha256
done

# Convert snake_case column names to camelCase
echo "user_id\nfirst_name\nlast_name" | python texttransform.py camel

# Sort a file and show top 10 unique entries
cat access.log | python texttransform.py extract-ips | \
    python texttransform.py sort | \
    python texttransform.py unique | \
    python texttransform.py head --arg 10

# Base64 encode output of another command
echo -n "$(cat api_token.txt)" | python texttransform.py base64-encode
```

**What You Learned:**
- Any command without `--text` or `--file` reads from stdin
- `--no-newline` / `-n` flag suppresses the trailing newline (for embedding in vars)
- TextTransform output is always clean text — perfect for piping

---

## Example 6: Chain Transforms

**Scenario:** You need to apply multiple transformations to normalize user input, process data, or build pipelines in one command.

**Steps:**

```bash
# Use case: normalize a blog post title to a URL slug
python texttransform.py chain --commands "trim,lower,slug" \
    --text "  My Amazing Blog Post: Part 1!  "
# Output: my-amazing-blog-post-part-1

# Use case: prepare text for comparison (trim + lower)
python texttransform.py chain --commands "trim,lower" \
    --text "  Hello World  "
# Output: hello world

# Use case: process log file (remove empty lines, sort, unique)
python texttransform.py chain \
    --commands "trim-lines,remove-empty,sort,unique" \
    --file messy_list.txt

# Use case: hash after normalizing (trim + sha256)
python texttransform.py chain --commands "trim,sha256" \
    --text "  my password with spaces  "

# Use case: show numbered top-10 lines
python texttransform.py chain --commands "head:10,number" \
    --file large_log.txt

# Use case: extract and sort URLs from HTML
python texttransform.py chain --commands "extract-urls,sort,unique" \
    --file page.html

# Use case: encode then get length of encoded string
python texttransform.py chain --commands "base64-encode,length" \
    --text "hello world"
# Output: 16 (length of "aGVsbG8gd29ybGQ=" )

# Use case: prettify then minify (roundtrip check)
python texttransform.py chain --commands "json-pretty,json-minify" \
    --file config.json
```

**Chain Syntax:**
- Comma-separated command names: `"trim,lower,slug"`
- Use `:ARG` for parameterized commands: `"head:10,sort,unique"`
- Applied left-to-right: first transform's output = next transform's input

**What You Learned:**
- Chain mode eliminates multiple piped commands
- `:ARG` syntax passes arguments to parameterized commands
- Any of the 64 commands can be used in a chain

---

## Example 7: JSON Operations

**Scenario:** You're debugging an API, working with configuration files, or processing JSON data from a CLI.

**Steps:**

```bash
# Prettify minified JSON
python texttransform.py json-pretty --text '{"status":"ok","code":200,"data":{"user":"logan","role":"admin"}}'
# Output:
# {
#   "status": "ok",
#   "code": 200,
#   "data": {
#     "user": "logan",
#     "role": "admin"
#   }
# }

# Minify for transmission/storage
python texttransform.py json-minify --file config.json
# Output: {"key":"value","nested":{"a":1,"b":2}}

# List all keys (sorted) from a JSON object
python texttransform.py json-keys --text '{"zebra":1,"alpha":2,"middle":3}'
# Output:
# alpha
# middle
# zebra

# List keys from an array of objects
python texttransform.py json-keys --text '[{"name":"a","age":1},{"name":"b","city":"x"}]'
# Output: (all unique keys from all objects)
# age
# city
# name

# Pipe from curl
curl -s https://api.github.com/repos/DonkRonk17 | python texttransform.py json-pretty

# Escape a string for use inside JSON
python texttransform.py json-escape --text 'He said "hello" and left'
# Output: He said \"hello\" and left

# Unescape a JSON-escaped string
python texttransform.py json-unescape --text 'He said \"hello\" and left'
# Output: He said "hello" and left
```

**What You Learned:**
- `json-pretty` preserves all data, just reformats
- `json-keys` works on both objects and arrays-of-objects
- `json-escape`/`json-unescape` work on string values, not full JSON documents

---

## Example 8: Pattern Extraction

**Scenario:** You have a large log file, HTML document, or data dump and need to extract specific patterns.

**Steps:**

```bash
# Extract all email addresses from a file
python texttransform.py extract-emails --file database_export.csv
# Output (one per line):
# john@example.com
# support@company.org
# admin@beacon-hq.com

# Extract all URLs from an HTML file
python texttransform.py extract-urls --file index.html
# Output:
# https://example.com/page1
# https://api.service.com/v2/data

# Extract all IP addresses from an access log
python texttransform.py extract-ips --file access.log
# Output:
# 192.168.1.1
# 10.0.0.255
# 172.16.0.1

# Extract all number sequences
python texttransform.py extract-digits --text "Order #12345 for $99.99 on 2026-03-10"
# Output:
# 12345
# 99
# 99
# 2026
# 03
# 10

# Combine: extract and count unique IPs
python texttransform.py extract-ips --file access.log | \
    python texttransform.py sort | \
    python texttransform.py unique | \
    python texttransform.py count

# Combine: extract emails, sort, deduplicate
python texttransform.py chain --commands "extract-emails,sort,unique" \
    --file mailing_list.txt
```

**What You Learned:**
- All `extract-*` commands return one match per line
- Empty output means no matches (not an error — exit code 0)
- Combine with `sort`, `unique`, `count` for analytics

---

## Example 9: Text Formatting

**Scenario:** You need to prepare text for display, storage, or transmission with specific width, padding, or whitespace requirements.

**Steps:**

```bash
# Wrap long text at 60 characters
python texttransform.py wrap --arg 60 \
    --text "The quick brown fox jumps over the lazy dog and then ran away quickly through the forest"
# Output (wrapped at word boundaries):
# The quick brown fox jumps over the lazy dog and then ran
# away quickly through the forest

# Indent all lines (e.g., for code blocks)
python texttransform.py indent --text "line1
line2
line3"
# Output:
#     line1
#     line2
#     line3

# Custom indent prefix (e.g., markdown quote block)
python texttransform.py indent --arg "> " --text "This is quoted.
All lines are quoted."
# Output:
# > This is quoted.
# > All lines are quoted.

# Truncate long strings for display
python texttransform.py truncate --arg 50 \
    --text "This is a very long string that needs to be shortened for UI display purposes"
# Output: This is a very long string that needs to be s...

# Pad strings for table alignment
python texttransform.py pad-left --arg 20 --text "42"
# Output: "                  42" (right-aligned in 20 chars)

python texttransform.py pad-right --arg 20 --text "42"
# Output: "42                  " (left-aligned in 20 chars)

# Remove extra whitespace
python texttransform.py squeeze --text "too   many    spaces   here"
# Output: too many spaces here

# Strip whitespace from each line
python texttransform.py trim-lines --file messy.txt
```

**What You Learned:**
- `wrap` is word-aware — won't break mid-word
- `indent` with `--arg` accepts any string prefix
- `pad-left`/`pad-right` are great for fixed-width output formatting
- `truncate` always appends `...` if text was cut

---

## Example 10: File Input

**Scenario:** You need to process large files that aren't practical to paste as `--text` arguments.

**Steps:**

```bash
# Prettify a large JSON file
python texttransform.py json-pretty --file large_data.json > formatted.json

# Extract all emails from a log file
python texttransform.py extract-emails --file /var/log/mail.log > email_list.txt

# Sort a large word list
python texttransform.py sort --file wordlist.txt > sorted.txt

# Count lines in a file
python texttransform.py count --file large_file.txt

# Base64-encode a file's content
python texttransform.py base64-encode --file config.json

# Hash a configuration file's content
python texttransform.py sha256 --file config.yaml

# Chain operations on a file
python texttransform.py chain --commands "trim-lines,remove-empty,sort,unique" \
    --file raw_list.txt > clean_list.txt

# Get first 20 lines of a large log
python texttransform.py head --arg 20 --file server.log
```

**What You Learned:**
- `--file` reads the entire file as one string
- Use `>` to redirect output to a new file
- File path can be absolute or relative
- Works with any text file (UTF-8 encoding)

---

## Example 11: Info/Stats Analysis

**Scenario:** You receive an unknown text blob and need to quickly understand what it contains before processing it.

**Steps:**

```bash
# Analyze a document
python texttransform.py info --file README.md
```

**Expected Output:**
```
TextTransform - Text Analysis
========================================
  Characters (total):    12847
  Characters (no space): 10423
  Words:                 1893
  Lines:                 401
  Paragraphs:            47
  Unique words:          687
  Avg word length:       5.5
  Avg line length:       32.0

  Encoding hashes:
    MD5:    a3f2b1c9...
    SHA256: 8d4e7f2a...
```

```bash
# Analyze text with contact info
python texttransform.py info --text "Contact us at support@example.com
Visit https://example.com or https://docs.example.com
Server at 192.168.1.100"
```

**Expected Output (additional section):**
```
  Emails found: 1
  URLs found: 2
  IPs found: 1
```

**What You Learned:**
- `info` gives a full statistical profile in one command
- Automatically detects and counts emails, URLs, IPs when present
- Outputs both MD5 and SHA256 hashes for integrity verification
- Great for quickly profiling an unknown file before processing

---

## Example 12: Real-World API Workflow

**Scenario:** You're building a REST API integration script and need several text transformations as part of the workflow.

**Steps:**

```bash
#!/bin/bash
# Complete API authentication workflow using TextTransform

API_KEY="my-secret-api-key-2026"
API_SECRET="super-secret-value"
TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

# 1. Hash the API secret for signing
KEY_HASH=$(python texttransform.py sha256 --text "$API_KEY")

# 2. Create the auth token (key_hash:timestamp)
AUTH_RAW="$KEY_HASH:$TIMESTAMP"

# 3. Base64-encode for the Authorization header
AUTH_TOKEN=$(python texttransform.py base64-encode --text "$AUTH_RAW")

# 4. URL-encode parameters
QUERY_PARAMS=$(python texttransform.py url-encode --text "status=active&sort=created_at")

# 5. Make the API call and prettify the response
curl -s \
    -H "Authorization: Bearer $AUTH_TOKEN" \
    "https://api.example.com/users?$QUERY_PARAMS" \
    | python texttransform.py json-pretty

# 6. Extract specific field (combine with jq or grep)
curl -s "https://api.example.com/users" \
    | python texttransform.py json-pretty \
    | python texttransform.py grep --arg '"email"'
```

**What You Learned:**
- TextTransform fits naturally into bash workflows
- Assign output to variables with `$(...)`
- Chain with `curl`, `jq`, `grep`, and other tools
- No browser needed for any of these operations — fully local

---

## Example 13: Python API Usage

**Scenario:** You want to use TextTransform programmatically inside your Python application.

**Steps:**

```python
from texttransform import TextTransformer

t = TextTransformer()

# Example 1: Normalize user input
def normalize_username(raw: str) -> str:
    """Convert any string to a valid username slug."""
    trimmed = t.transform(raw, "trim")
    lowered = t.transform(trimmed, "lower")
    return t.transform(lowered, "slug")

print(normalize_username("  John Doe Jr.  "))  # john-doe-jr

# Example 2: Hash before database storage
def hash_for_storage(value: str) -> str:
    """Hash a value for comparison storage."""
    trimmed = t.transform(value, "trim")
    return t.transform(trimmed, "sha256")

db_hash = hash_for_storage("  user@example.com  ")

# Example 3: Process a batch of items
names = ["myVariableName", "another_function", "PascalCaseClass"]
snake_names = [t.transform(n, "snake") for n in names]
# ["my_variable_name", "another_function", "pascal_case_class"]

# Example 4: Extract and process patterns from text
log_entry = "Error at 192.168.1.1: contact admin@company.com immediately"
emails = t.transform(log_entry, "extract-emails").splitlines()
ips = t.transform(log_entry, "extract-ips").splitlines()
for email in emails:
    alert_team(email)
for ip in ips:
    check_ip(ip)

# Example 5: Safe JSON embedding
user_message = 'He said "hello" and typed C:\\Users\\john'
safe_for_json = t.transform(user_message, "json-escape")
json_payload = f'{{"message": "{safe_for_json}"}}'

# Example 6: Get all available commands
all_commands = t.commands
encoding_cmds = [c for c in all_commands if "encode" in c or "decode" in c]
```

**Expected Behavior:**
- `TextTransformer()` instantiates in < 1ms
- All transforms are pure functions (no side effects, no I/O)
- Thread-safe (no shared mutable state)
- Returns strings always — no type surprises

---

## Example 14: Error Handling

**Scenario:** You want to build robust scripts that handle TextTransform errors gracefully.

**Steps:**

```python
from texttransform import TextTransformer

t = TextTransformer()

# Graceful base64 decode with validation
def safe_base64_decode(encoded: str) -> tuple[bool, str]:
    """Returns (success, result_or_error)."""
    try:
        return True, t.transform(encoded, "base64-decode")
    except RuntimeError as e:
        return False, str(e)

success, result = safe_base64_decode("aGVsbG8=")   # True, "hello"
success, result = safe_base64_decode("not!valid")   # False, "Transform failed..."

# Unknown command detection
def safe_transform(text: str, command: str) -> str:
    try:
        return t.transform(text, command)
    except ValueError:
        print(f"[!] Unknown command: {command}")
        print(f"    Available: {', '.join(t.commands[:5])}...")
        return text  # return unchanged

# JSON parse safety
def safe_json_pretty(text: str) -> str:
    try:
        return t.transform(text, "json-pretty")
    except RuntimeError:
        return text  # return as-is if not valid JSON
```

```bash
# CLI error handling: check exit code
python texttransform.py base64-decode --text "bad-input" > /dev/null 2>&1
if [ $? -ne 0 ]; then echo "Decode failed!"; fi

# Redirect stderr to capture error messages
ERROR=$(python texttransform.py hex-decode --text "not hex" 2>&1 1>/dev/null)
echo "Error was: $ERROR"
```

**What You Learned:**
- All transform errors raise `RuntimeError` with descriptive messages
- Unknown commands raise `ValueError`
- CLI exits with code 1 on error (scriptable with `$?`)
- Type errors (non-string input) raise `TypeError`

---

## Example 15: AI Agent Integration

**Scenario:** ATLAS, Forge, or other Team Brain agents need text transformations during their workflows.

**Steps:**

```python
# atlas_workflow.py - Example agent integration

from texttransform import TextTransformer

t = TextTransformer()

# Normalize agent names for file paths
def agent_to_file_prefix(agent_name: str) -> str:
    """Convert agent name to safe file prefix."""
    return t.transform(agent_name.upper().strip(), "slug")

# "ATLAS - Builder" -> "atlas-builder"
prefix = agent_to_file_prefix("ATLAS - Builder")

# Generate stable session ID from timestamp + agent
import time
raw = f"atlas-{time.time()}"
session_id = t.transform(raw, "sha256")[:12]

# Safe Synapse message embedding
def embed_in_message(user_data: str) -> str:
    """Safely embed user data in a Synapse message."""
    return t.transform(user_data, "json-escape")

# Minify JSON payloads before Synapse transmission (saves tokens)
def compact_for_synapse(data: dict) -> str:
    import json
    full_json = json.dumps(data)
    return t.transform(full_json, "json-minify")

# Extract and validate email addresses from BCH messages
def extract_emails_from_message(message: str) -> list:
    result = t.transform(message, "extract-emails")
    return [e for e in result.splitlines() if e]

# Standardize tool names across all agents
def standardize_tool_name(name: str) -> str:
    """Convert any tool name format to PascalCase."""
    return t.transform(name, "pascal")

# "text-transform" -> "TextTransform"
# "text_transform" -> "TextTransform"
# "textTransform" -> "Texttransform" (note: camelCase is handled)
```

**What You Learned:**
- TextTransformer is safe to import and reuse across a session
- Zero I/O means no file system side effects
- All methods are deterministic — same input = same output every time
- Great for generating consistent IDs, slugs, and hashes in agent workflows

---

*TextTransform v1.0.0 — Built by ATLAS (Team Brain) for Logan Smith / Metaphy LLC*
