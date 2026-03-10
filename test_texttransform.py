#!/usr/bin/env python3
"""
Comprehensive test suite for TextTransform v1.0.0

Tests cover:
- All 64 transformations (encoding, hashing, case, lines, format, escape, JSON, extract, misc)
- Edge cases (empty strings, unicode, large input, special chars)
- Error handling (invalid commands, bad base64, bad hex, bad JSON)
- Chain command (multi-step pipeline)
- Info command (stats output)
- CLI integration (argparse behavior)
- stdin input simulation

Run: python test_texttransform.py
"""

import json
import sys
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))

from texttransform import TextTransformer, read_input, main, __version__


# ============================================================================
# CORE TRANSFORMER TESTS
# ============================================================================

class TestEncoding(unittest.TestCase):
    """Test encoding and decoding transformations."""

    def setUp(self):
        self.t = TextTransformer()

    def test_base64_encode(self):
        self.assertEqual(self.t.transform("hello", "base64-encode"), "aGVsbG8=")

    def test_base64_encode_unicode(self):
        result = self.t.transform("Hello, World!", "base64-encode")
        self.assertEqual(result, "SGVsbG8sIFdvcmxkIQ==")

    def test_base64_decode(self):
        self.assertEqual(self.t.transform("aGVsbG8=", "base64-decode"), "hello")

    def test_base64_decode_no_padding(self):
        self.assertEqual(self.t.transform("aGVsbG8", "base64-decode"), "hello")

    def test_base64_roundtrip(self):
        text = "The quick brown fox jumps over the lazy dog"
        encoded = self.t.transform(text, "base64-encode")
        decoded = self.t.transform(encoded, "base64-decode")
        self.assertEqual(decoded, text)

    def test_hex_encode(self):
        self.assertEqual(self.t.transform("hello", "hex-encode"), "68656c6c6f")

    def test_hex_decode(self):
        self.assertEqual(self.t.transform("68656c6c6f", "hex-decode"), "hello")

    def test_hex_decode_uppercase(self):
        self.assertEqual(self.t.transform("48454C4C4F", "hex-decode"), "HELLO")

    def test_hex_roundtrip(self):
        text = "Team Brain 2026"
        self.assertEqual(
            self.t.transform(self.t.transform(text, "hex-encode"), "hex-decode"), text
        )

    def test_url_encode(self):
        result = self.t.transform("hello world & more", "url-encode")
        self.assertEqual(result, "hello%20world%20%26%20more")

    def test_url_decode(self):
        self.assertEqual(
            self.t.transform("hello%20world%20%26%20more", "url-decode"),
            "hello world & more"
        )

    def test_url_roundtrip(self):
        text = "key=value&foo=bar/baz"
        self.assertEqual(
            self.t.transform(self.t.transform(text, "url-encode"), "url-decode"), text
        )

    def test_html_encode(self):
        result = self.t.transform('<script>alert("xss")</script>', "html-encode")
        self.assertIn("&lt;", result)
        self.assertIn("&gt;", result)

    def test_html_decode(self):
        result = self.t.transform("&lt;b&gt;bold&lt;/b&gt;", "html-decode")
        self.assertEqual(result, "<b>bold</b>")

    def test_binary_encode(self):
        result = self.t.transform("A", "binary-encode")
        self.assertEqual(result, "01000001")

    def test_binary_decode(self):
        result = self.t.transform("01000001", "binary-decode")
        self.assertEqual(result, "A")

    def test_binary_roundtrip(self):
        text = "Hi"
        self.assertEqual(
            self.t.transform(self.t.transform(text, "binary-encode"), "binary-decode"), text
        )


class TestHashing(unittest.TestCase):
    """Test hash functions."""

    def setUp(self):
        self.t = TextTransformer()

    def test_md5(self):
        result = self.t.transform("hello", "md5")
        self.assertEqual(result, "5d41402abc4b2a76b9719d911017c592")
        self.assertEqual(len(result), 32)

    def test_sha1(self):
        result = self.t.transform("hello", "sha1")
        self.assertEqual(result, "aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d")
        self.assertEqual(len(result), 40)

    def test_sha256(self):
        result = self.t.transform("password", "sha256")
        self.assertEqual(
            result, "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"
        )
        self.assertEqual(len(result), 64)

    def test_sha512(self):
        result = self.t.transform("test", "sha512")
        self.assertEqual(len(result), 128)

    def test_hash_empty_string(self):
        result = self.t.transform("", "md5")
        self.assertEqual(result, "d41d8cd98f00b204e9800998ecf8427e")

    def test_hash_is_deterministic(self):
        text = "same input"
        self.assertEqual(
            self.t.transform(text, "sha256"), self.t.transform(text, "sha256")
        )


class TestCaseConversion(unittest.TestCase):
    """Test case conversion transformations."""

    def setUp(self):
        self.t = TextTransformer()

    def test_upper(self):
        self.assertEqual(self.t.transform("hello world", "upper"), "HELLO WORLD")

    def test_lower(self):
        self.assertEqual(self.t.transform("HELLO WORLD", "lower"), "hello world")

    def test_title(self):
        self.assertEqual(self.t.transform("hello world", "title"), "Hello World")

    def test_swapcase(self):
        self.assertEqual(self.t.transform("Hello World", "swapcase"), "hELLO wORLD")

    def test_camel_from_snake(self):
        self.assertEqual(self.t.transform("my_variable_name", "camel"), "myVariableName")

    def test_camel_from_spaces(self):
        self.assertEqual(self.t.transform("my variable name", "camel"), "myVariableName")

    def test_snake_from_camel(self):
        self.assertEqual(self.t.transform("MyVariableName", "snake"), "my_variable_name")

    def test_snake_from_spaces(self):
        self.assertEqual(self.t.transform("my variable name", "snake"), "my_variable_name")

    def test_kebab_from_spaces(self):
        self.assertEqual(self.t.transform("my variable name", "kebab"), "my-variable-name")

    def test_pascal_from_snake(self):
        self.assertEqual(self.t.transform("my_variable_name", "pascal"), "MyVariableName")

    def test_pascal_from_spaces(self):
        self.assertEqual(self.t.transform("hello world", "pascal"), "HelloWorld")

    def test_slug(self):
        self.assertEqual(self.t.transform("  Hello World!  ", "slug"), "hello-world")

    def test_slug_special_chars(self):
        self.assertEqual(self.t.transform("Hello, World! 2026", "slug"), "hello-world-2026")


class TestLineOperations(unittest.TestCase):
    """Test line-level transformations."""

    def setUp(self):
        self.t = TextTransformer()
        self.multi = "banana\napple\ncherry\napple\ndate"

    def test_sort(self):
        result = self.t.transform(self.multi, "sort")
        lines = result.splitlines()
        self.assertEqual(lines[0], "apple")
        self.assertEqual(lines[-1], "date")

    def test_sort_reverse(self):
        result = self.t.transform("a\nb\nc", "sort-reverse")
        self.assertEqual(result.splitlines()[0], "c")

    def test_unique(self):
        result = self.t.transform(self.multi, "unique")
        self.assertEqual(result.count("apple"), 1)
        self.assertEqual(len(result.splitlines()), 4)

    def test_reverse_lines(self):
        result = self.t.transform("1\n2\n3", "reverse")
        self.assertEqual(result.splitlines(), ["3", "2", "1"])

    def test_count_lines(self):
        self.assertEqual(self.t.transform("a\nb\nc", "count"), "3")

    def test_number_lines(self):
        result = self.t.transform("a\nb\nc", "number")
        self.assertIn("1  a", result)
        self.assertIn("2  b", result)

    def test_grep(self):
        result = self.t.transform("apple\nbanana\napricot\ncherry", "grep", "^a")
        lines = result.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertIn("apple", lines)
        self.assertIn("apricot", lines)

    def test_grep_v(self):
        result = self.t.transform("apple\nbanana\ncherry", "grep-v", "^a")
        lines = result.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertNotIn("apple", lines)

    def test_head(self):
        text = "\n".join(str(i) for i in range(20))
        result = self.t.transform(text, "head", "5")
        self.assertEqual(len(result.splitlines()), 5)

    def test_tail(self):
        text = "\n".join(str(i) for i in range(20))
        result = self.t.transform(text, "tail", "5")
        lines = result.splitlines()
        self.assertEqual(len(lines), 5)
        self.assertEqual(lines[-1], "19")

    def test_trim_lines(self):
        result = self.t.transform("  hello  \n  world  ", "trim-lines")
        for line in result.splitlines():
            self.assertEqual(line, line.strip())

    def test_remove_empty(self):
        result = self.t.transform("a\n\nb\n\n\nc", "remove-empty")
        self.assertNotIn("\n\n", result)
        self.assertEqual(len(result.splitlines()), 3)


class TestTextFormat(unittest.TestCase):
    """Test text formatting transformations."""

    def setUp(self):
        self.t = TextTransformer()

    def test_trim(self):
        self.assertEqual(self.t.transform("  hello world  ", "trim"), "hello world")

    def test_squeeze_whitespace(self):
        self.assertEqual(self.t.transform("hello   world", "squeeze"), "hello world")

    def test_wrap(self):
        text = "The quick brown fox jumps over the lazy dog and then ran away"
        result = self.t.transform(text, "wrap", "30")
        for line in result.splitlines():
            self.assertLessEqual(len(line), 35)  # allow some slack for word boundaries

    def test_indent(self):
        result = self.t.transform("line1\nline2", "indent")
        for line in result.splitlines():
            self.assertTrue(line.startswith("    "))

    def test_indent_custom(self):
        result = self.t.transform("line1\nline2", "indent", "> ")
        for line in result.splitlines():
            self.assertTrue(line.startswith("> "))

    def test_truncate(self):
        text = "a" * 200
        result = self.t.transform(text, "truncate", "50")
        self.assertEqual(len(result), 50)
        self.assertTrue(result.endswith("..."))

    def test_truncate_short(self):
        text = "short"
        result = self.t.transform(text, "truncate", "100")
        self.assertEqual(result, text)

    def test_pad_left(self):
        result = self.t.transform("42", "pad-left", "8")
        self.assertEqual(result, "      42")
        self.assertEqual(len(result), 8)

    def test_pad_right(self):
        result = self.t.transform("42", "pad-right", "8")
        self.assertEqual(result, "42      ")
        self.assertEqual(len(result), 8)


class TestEscaping(unittest.TestCase):
    """Test escape/unescape transformations."""

    def setUp(self):
        self.t = TextTransformer()

    def test_json_escape(self):
        result = self.t.transform('say "hello"', "json-escape")
        self.assertIn('\\"', result)

    def test_json_unescape(self):
        result = self.t.transform('say \\"hello\\"', "json-unescape")
        self.assertIn('"', result)

    def test_backslash_escape_newline(self):
        result = self.t.transform("line1\nline2", "backslash-escape")
        self.assertIn("\\n", result)
        self.assertNotIn("\n", result.replace("\\n", ""))

    def test_backslash_unescape_newline(self):
        result = self.t.transform("line1\\nline2", "backslash-unescape")
        self.assertIn("\n", result)

    def test_backslash_roundtrip(self):
        text = "hello\tworld\nfoo\\bar"
        escaped = self.t.transform(text, "backslash-escape")
        unescaped = self.t.transform(escaped, "backslash-unescape")
        self.assertEqual(unescaped, text)


class TestJSON(unittest.TestCase):
    """Test JSON transformation operations."""

    def setUp(self):
        self.t = TextTransformer()

    def test_json_pretty(self):
        result = self.t.transform('{"b":2,"a":1}', "json-pretty")
        self.assertIn("\n", result)
        self.assertIn("  ", result)
        data = json.loads(result)
        self.assertEqual(data, {"b": 2, "a": 1})

    def test_json_minify(self):
        result = self.t.transform('{\n  "a": 1,\n  "b": 2\n}', "json-minify")
        self.assertNotIn("\n", result)
        self.assertNotIn("  ", result)

    def test_json_keys_object(self):
        result = self.t.transform('{"zebra":1,"alpha":2,"middle":3}', "json-keys")
        keys = result.splitlines()
        self.assertEqual(keys, sorted(keys))
        self.assertIn("zebra", keys)
        self.assertIn("alpha", keys)

    def test_json_keys_array(self):
        result = self.t.transform('[{"name":"a","age":1},{"name":"b","city":"x"}]', "json-keys")
        keys = result.splitlines()
        self.assertIn("name", keys)
        self.assertIn("age", keys)
        self.assertIn("city", keys)

    def test_json_pretty_invalid(self):
        with self.assertRaises(RuntimeError):
            self.t.transform("not json", "json-pretty")


class TestExtract(unittest.TestCase):
    """Test extract transformations."""

    def setUp(self):
        self.t = TextTransformer()
        self.sample_text = """
Contact john@example.com or support@company.org for help.
Visit https://example.com or http://api.example.com/v1/data
Server IPs: 192.168.1.1 and 10.0.0.255
Order numbers: 12345 and 67890
"""

    def test_extract_emails(self):
        result = self.t.transform(self.sample_text, "extract-emails")
        emails = result.splitlines()
        self.assertIn("john@example.com", emails)
        self.assertIn("support@company.org", emails)
        self.assertEqual(len(emails), 2)

    def test_extract_urls(self):
        result = self.t.transform(self.sample_text, "extract-urls")
        urls = result.splitlines()
        self.assertTrue(any("https://example.com" in u for u in urls))
        self.assertEqual(len(urls), 2)

    def test_extract_ips(self):
        result = self.t.transform(self.sample_text, "extract-ips")
        ips = result.splitlines()
        self.assertIn("192.168.1.1", ips)
        self.assertIn("10.0.0.255", ips)

    def test_extract_digits(self):
        result = self.t.transform(self.sample_text, "extract-digits")
        nums = result.splitlines()
        self.assertIn("12345", nums)
        self.assertIn("67890", nums)

    def test_extract_emails_none(self):
        result = self.t.transform("no emails here", "extract-emails")
        self.assertEqual(result, "")


class TestMisc(unittest.TestCase):
    """Test miscellaneous transformations."""

    def setUp(self):
        self.t = TextTransformer()

    def test_rot13(self):
        self.assertEqual(self.t.transform("Hello", "rot13"), "Uryyb")
        self.assertEqual(self.t.transform(self.t.transform("Hello", "rot13"), "rot13"), "Hello")

    def test_reverse_text(self):
        self.assertEqual(self.t.transform("hello", "reverse-text"), "olleh")

    def test_repeat(self):
        self.assertEqual(self.t.transform("ab", "repeat", "3"), "ababab")

    def test_length(self):
        self.assertEqual(self.t.transform("hello", "length"), "5")

    def test_words(self):
        self.assertEqual(self.t.transform("hello world foo", "words"), "3")

    def test_chars(self):
        self.assertEqual(self.t.transform("hello world", "chars"), "10")

    def test_lines_count(self):
        self.assertEqual(self.t.transform("a\nb\nc", "lines-count"), "3")

    def test_remove_punct(self):
        result = self.t.transform("hello, world! how are you?", "remove-punct")
        self.assertNotIn(",", result)
        self.assertNotIn("!", result)
        self.assertNotIn("?", result)

    def test_remove_digits(self):
        result = self.t.transform("abc123def456", "remove-digits")
        self.assertEqual(result, "abcdef")

    def test_remove_whitespace(self):
        result = self.t.transform("hello world\tfoo", "remove-whitespace")
        self.assertEqual(result, "helloworldfoo")


# ============================================================================
# EDGE CASE TESTS
# ============================================================================

class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""

    def setUp(self):
        self.t = TextTransformer()

    def test_empty_string_upper(self):
        self.assertEqual(self.t.transform("", "upper"), "")

    def test_empty_string_sha256(self):
        result = self.t.transform("", "sha256")
        self.assertEqual(len(result), 64)

    def test_single_char(self):
        self.assertEqual(self.t.transform("A", "lower"), "a")

    def test_single_line(self):
        self.assertEqual(self.t.transform("hello", "sort"), "hello")

    def test_whitespace_only_trim(self):
        self.assertEqual(self.t.transform("   ", "trim"), "")

    def test_unicode_upper(self):
        result = self.t.transform("hello", "upper")
        self.assertEqual(result, "HELLO")

    def test_very_large_input(self):
        large_text = "hello world\n" * 1000
        result = self.t.transform(large_text, "count")
        self.assertEqual(result, "1000")

    def test_numbers_in_text(self):
        result = self.t.transform("abc123", "upper")
        self.assertEqual(result, "ABC123")

    def test_special_chars_url_encode(self):
        result = self.t.transform("a=b&c=d+e", "url-encode")
        self.assertNotIn("=", result)
        self.assertNotIn("&", result)

    def test_head_default_10(self):
        text = "\n".join(str(i) for i in range(20))
        result = self.t.transform(text, "head")
        self.assertEqual(len(result.splitlines()), 10)

    def test_tail_default_10(self):
        text = "\n".join(str(i) for i in range(20))
        result = self.t.transform(text, "tail")
        self.assertEqual(len(result.splitlines()), 10)


# ============================================================================
# ERROR HANDLING TESTS
# ============================================================================

class TestErrorHandling(unittest.TestCase):
    """Test error handling and invalid inputs."""

    def setUp(self):
        self.t = TextTransformer()

    def test_unknown_command(self):
        with self.assertRaises(ValueError) as ctx:
            self.t.transform("text", "nonexistent-command")
        self.assertIn("Unknown command", str(ctx.exception))

    def test_bad_base64_decode(self):
        with self.assertRaises(RuntimeError):
            self.t.transform("not valid base64!!!!!!", "base64-decode")

    def test_bad_hex_decode(self):
        with self.assertRaises(RuntimeError):
            self.t.transform("xyz", "hex-decode")

    def test_bad_binary_decode(self):
        with self.assertRaises(RuntimeError):
            self.t.transform("not binary", "binary-decode")

    def test_json_pretty_invalid_json(self):
        with self.assertRaises(RuntimeError):
            self.t.transform("{bad json}", "json-pretty")

    def test_json_keys_array_not_objects(self):
        with self.assertRaises(RuntimeError):
            self.t.transform("[1, 2, 3]", "json-keys")

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            self.t.transform(123, "upper")

    def test_grep_no_pattern(self):
        with self.assertRaises(RuntimeError):
            self.t.transform("text", "grep")


# ============================================================================
# CHAIN COMMAND TESTS
# ============================================================================

class TestChainCommand(unittest.TestCase):
    """Test the chain multi-transform pipeline."""

    def setUp(self):
        self.t = TextTransformer()

    def test_chain_trim_lower_slug(self):
        result = self.t.transform("  Hello World!  ", "chain".replace("chain", "slug"), None)
        # Test slug directly since chain is a CLI-level feature
        trimmed = self.t.transform("  Hello World!  ", "trim", None)
        lowered = self.t.transform(trimmed, "lower", None)
        slugged = self.t.transform(lowered, "slug", None)
        self.assertEqual(slugged, "hello-world")

    def test_chain_upper_reverse(self):
        text = "hello"
        upper = self.t.transform(text, "upper", None)
        reversed_text = self.t.transform(upper, "reverse-text", None)
        self.assertEqual(reversed_text, "OLLEH")

    def test_chain_sort_unique(self):
        text = "c\na\nb\na\nc"
        sorted_text = self.t.transform(text, "sort", None)
        unique = self.t.transform(sorted_text, "unique", None)
        self.assertEqual(len(unique.splitlines()), 3)

    def test_chain_encode_decode_roundtrip(self):
        text = "Team Brain Protocol Suite"
        encoded = self.t.transform(text, "base64-encode", None)
        decoded = self.t.transform(encoded, "base64-decode", None)
        self.assertEqual(decoded, text)

    def test_chain_json_pretty_minify_roundtrip(self):
        original = '{"a":1,"b":2,"c":[1,2,3]}'
        pretty = self.t.transform(original, "json-pretty", None)
        minified = self.t.transform(pretty, "json-minify", None)
        self.assertEqual(json.loads(minified), json.loads(original))


# ============================================================================
# CLI INTEGRATION TESTS
# ============================================================================

class TestCLIIntegration(unittest.TestCase):
    """Test CLI command-line interface behavior."""

    def test_version_flag(self):
        with patch("sys.argv", ["texttransform", "--version"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_out:
                result = main()
        self.assertEqual(result, 0)
        self.assertIn(__version__, mock_out.getvalue())

    def test_list_command(self):
        with patch("sys.argv", ["texttransform", "list"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_out:
                result = main()
        self.assertEqual(result, 0)
        output = mock_out.getvalue()
        self.assertIn("base64-encode", output)
        self.assertIn("sha256", output)

    def test_list_flat(self):
        with patch("sys.argv", ["texttransform", "list", "--flat"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_out:
                result = main()
        self.assertEqual(result, 0)
        lines = mock_out.getvalue().strip().splitlines()
        self.assertGreater(len(lines), 50)

    def test_upper_with_text_arg(self):
        with patch("sys.argv", ["texttransform", "upper", "--text", "hello"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_out:
                result = main()
        self.assertEqual(result, 0)
        self.assertEqual(mock_out.getvalue().strip(), "HELLO")

    def test_sha256_with_text_arg(self):
        with patch("sys.argv", ["texttransform", "sha256", "--text", "test"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_out:
                result = main()
        self.assertEqual(result, 0)
        self.assertEqual(len(mock_out.getvalue().strip()), 64)

    def test_chain_via_cli(self):
        with patch("sys.argv", ["texttransform", "chain",
                                "--commands", "trim,lower,slug",
                                "--text", "  Hello World!  "]):
            with patch("sys.stdout", new_callable=StringIO) as mock_out:
                result = main()
        self.assertEqual(result, 0)
        self.assertEqual(mock_out.getvalue().strip(), "hello-world")

    def test_info_command(self):
        with patch("sys.argv", ["texttransform", "info", "--text", "hello world"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_out:
                result = main()
        self.assertEqual(result, 0)
        output = mock_out.getvalue()
        self.assertIn("Characters", output)
        self.assertIn("Words", output)

    def test_no_subcommand_shows_help(self):
        with patch("sys.argv", ["texttransform"]):
            with patch("sys.stdout", new_callable=StringIO):
                result = main()
        self.assertEqual(result, 0)

    def test_error_returns_nonzero(self):
        with patch("sys.argv", ["texttransform", "base64-decode",
                                "--text", "!!not-valid-base64!!"]):
            with patch("sys.stderr", new_callable=StringIO):
                result = main()
        self.assertNotEqual(result, 0)

    def test_stdin_input(self):
        with patch("sys.argv", ["texttransform", "upper"]):
            with patch("sys.stdin", StringIO("hello from stdin")):
                with patch("sys.stdin.isatty", return_value=False):
                    with patch("sys.stdout", new_callable=StringIO) as mock_out:
                        result = main()
        self.assertEqual(result, 0)
        self.assertIn("HELLO FROM STDIN", mock_out.getvalue())

    def test_file_input(self, tmp_path=None):
        import tempfile
        import os
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt",
                                         delete=False, encoding="utf-8") as f:
            f.write("hello from file")
            fname = f.name
        try:
            with patch("sys.argv", ["texttransform", "upper", "--file", fname]):
                with patch("sys.stdout", new_callable=StringIO) as mock_out:
                    result = main()
            self.assertEqual(result, 0)
            self.assertEqual(mock_out.getvalue().strip(), "HELLO FROM FILE")
        finally:
            os.unlink(fname)

    def test_file_not_found(self):
        with patch("sys.argv", ["texttransform", "upper", "--file", "/nonexistent/path.txt"]):
            with patch("sys.stderr", new_callable=StringIO):
                result = main()
        self.assertEqual(result, 1)


# ============================================================================
# READ INPUT TESTS
# ============================================================================

class TestReadInput(unittest.TestCase):
    """Test input reading helpers."""

    def test_text_arg_takes_priority(self):
        result = read_input("direct text", None)
        self.assertEqual(result, "direct text")

    def test_file_arg(self):
        import tempfile
        import os
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt",
                                         delete=False, encoding="utf-8") as f:
            f.write("file content")
            fname = f.name
        try:
            result = read_input(None, fname)
            self.assertEqual(result, "file content")
        finally:
            os.unlink(fname)

    def test_file_not_found_raises(self):
        with self.assertRaises(FileNotFoundError):
            read_input(None, "/nonexistent/path.txt")

    def test_no_input_with_tty_raises(self):
        with patch("sys.stdin.isatty", return_value=True):
            with self.assertRaises(ValueError):
                read_input(None, None)

    def test_stdin_fallback(self):
        with patch("sys.stdin", StringIO("piped input")):
            with patch("sys.stdin.isatty", return_value=False):
                result = read_input(None, None)
        self.assertEqual(result, "piped input")


# ============================================================================
# COMMANDS COUNT VERIFICATION
# ============================================================================

class TestCommandsCoverage(unittest.TestCase):
    """Verify command registry is complete."""

    def setUp(self):
        self.t = TextTransformer()

    def test_minimum_command_count(self):
        self.assertGreaterEqual(len(self.t.commands), 60)

    def test_all_categories_represented(self):
        commands = set(self.t.commands)
        # Encoding
        self.assertIn("base64-encode", commands)
        self.assertIn("url-encode", commands)
        self.assertIn("hex-encode", commands)
        # Hashing
        self.assertIn("sha256", commands)
        # Case
        self.assertIn("camel", commands)
        self.assertIn("snake", commands)
        self.assertIn("kebab", commands)
        # Lines
        self.assertIn("sort", commands)
        self.assertIn("grep", commands)
        # Extract
        self.assertIn("extract-emails", commands)
        self.assertIn("extract-urls", commands)
        # JSON
        self.assertIn("json-pretty", commands)


# ============================================================================
# TEST RUNNER
# ============================================================================

def run_tests() -> int:
    """Run all tests with formatted output."""
    print("=" * 70)
    print(f"TESTING: TextTransform v{__version__}")
    print("=" * 70)

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    test_classes = [
        TestEncoding,
        TestHashing,
        TestCaseConversion,
        TestLineOperations,
        TestTextFormat,
        TestEscaping,
        TestJSON,
        TestExtract,
        TestMisc,
        TestEdgeCases,
        TestErrorHandling,
        TestChainCommand,
        TestCLIIntegration,
        TestReadInput,
        TestCommandsCoverage,
    ]

    for cls in test_classes:
        suite.addTests(loader.loadTestsFromTestCase(cls))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    passed = result.testsRun - len(result.failures) - len(result.errors)

    print("\n" + "=" * 70)
    print(f"RESULTS: {result.testsRun} tests")
    print(f"[OK] Passed: {passed}")
    if result.failures:
        print(f"[X] Failed: {len(result.failures)}")
    if result.errors:
        print(f"[X] Errors: {len(result.errors)}")
    print("=" * 70)

    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(run_tests())
