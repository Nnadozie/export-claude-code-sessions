#!/usr/bin/env python3
"""
Export Claude Code Session Transcripts

A utility to extract and format Claude Code session history from JSONL files
into human-readable conversation transcripts.

Usage:
    python3 export_session.py <input.jsonl> <output.txt>
    python3 export_session.py --latest <output.txt>
    python3 export_session.py --help

Author: Community
License: MIT
"""

import json
import sys
import os
import glob
from pathlib import Path
from datetime import datetime


def find_latest_session():
    """Find the most recently modified Claude Code session file."""
    home = Path.home()
    patterns = [
        home / ".claude" / "projects" / "*" / "*.jsonl",
        home / ".config" / "claude" / "projects" / "*" / "*.jsonl",
    ]

    all_files = []
    for pattern in patterns:
        all_files.extend(glob.glob(str(pattern)))

    if not all_files:
        return None

    # Sort by modification time, most recent first
    all_files.sort(key=os.path.getmtime, reverse=True)
    return all_files[0]


def extract_conversation(jsonl_file, output_file):
    """
    Extract readable conversation from Claude JSONL session file.

    Args:
        jsonl_file: Path to the JSONL session file
        output_file: Path to the output text file

    Returns:
        dict: Statistics about the extraction (lines, messages, etc.)
    """
    stats = {
        'user_messages': 0,
        'assistant_messages': 0,
        'tool_calls': 0,
        'total_lines': 0
    }

    with open(jsonl_file, 'r') as f:
        lines = f.readlines()

    with open(output_file, 'w') as out:
        out.write("=" * 80 + "\n")
        out.write("CLAUDE CODE SESSION - CONVERSATION TRANSCRIPT\n")
        out.write("=" * 80 + "\n")
        out.write(f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        out.write(f"Source: {jsonl_file}\n")
        out.write("=" * 80 + "\n\n")

        for line in lines:
            try:
                obj = json.loads(line)

                # Extract message content
                if 'message' in obj and 'content' in obj['message']:
                    role = obj['message'].get('role', 'unknown')
                    content = obj['message']['content']

                    if role == 'user':
                        stats['user_messages'] += 1
                        out.write("\n" + "=" * 80 + "\n")
                        out.write("USER:\n")
                        out.write("=" * 80 + "\n")
                    elif role == 'assistant':
                        stats['assistant_messages'] += 1
                        out.write("\n" + "-" * 80 + "\n")
                        out.write("ASSISTANT:\n")
                        out.write("-" * 80 + "\n")

                    # Handle both string content and list of content blocks
                    if isinstance(content, str):
                        # Simple string content - write directly
                        out.write(content + "\n")
                        stats['total_lines'] += content.count('\n') + 1
                    elif isinstance(content, list):
                        # List of content blocks - process each
                        for block in content:
                            if isinstance(block, dict):
                                if block.get('type') == 'text':
                                    text = block.get('text', '')
                                    out.write(text + "\n")
                                    stats['total_lines'] += text.count('\n') + 1
                                elif block.get('type') == 'tool_use':
                                    stats['tool_calls'] += 1
                                    tool_name = block.get('name', 'unknown')
                                    out.write(f"\n[TOOL CALL: {tool_name}]\n")
                                    params = block.get('input', {})
                                    if params:
                                        out.write(json.dumps(params, indent=2) + "\n")
                                elif block.get('type') == 'tool_result':
                                    out.write(f"\n[TOOL RESULT]\n")
                                    result = block.get('content', '')
                                    if isinstance(result, str):
                                        if len(result) > 2000:
                                            out.write(f"{result[:2000]}...\n[truncated {len(result)} chars]\n")
                                        else:
                                            out.write(result + "\n")
                            elif isinstance(block, str):
                                # String in list - write directly
                                out.write(block + "\n")
                                stats['total_lines'] += block.count('\n') + 1

                    out.write("\n")

            except json.JSONDecodeError:
                continue
            except Exception as e:
                print(f"Warning: Error processing line: {e}", file=sys.stderr)
                continue

        out.write("\n" + "=" * 80 + "\n")
        out.write("END OF TRANSCRIPT\n")
        out.write("=" * 80 + "\n")

    return stats


def print_help():
    """Print usage information."""
    help_text = """
Export Claude Code Session Transcripts

USAGE:
    python3 export_session.py <input.jsonl> <output.txt>
    python3 export_session.py --latest <output.txt>
    python3 export_session.py --help

EXAMPLES:
    # Export a specific session file
    python3 export_session.py ~/.claude/projects/my-project/session-123.jsonl output.txt

    # Export the most recent session
    python3 export_session.py --latest latest-session.txt

    # Show this help
    python3 export_session.py --help

ARGUMENTS:
    input.jsonl     Path to Claude Code JSONL session file
    output.txt      Path where the transcript will be saved
    --latest        Automatically find and export the most recent session
    --help, -h      Show this help message

SESSION FILE LOCATIONS:
    Claude Code typically stores session files in:
    - ~/.claude/projects/[project-name]/[session-id].jsonl
    - ~/.config/claude/projects/[project-name]/[session-id].jsonl

OUTPUT FORMAT:
    The transcript includes:
    - All USER messages
    - All ASSISTANT responses
    - Tool calls (Read, Write, Edit, Bash, etc.)
    - Tool results (truncated if too long)
    - Timestamps and metadata

For more information, visit:
https://github.com/Nnadozie/export-claude-code-sessions
"""
    print(help_text)


def main():
    """Main entry point."""
    if len(sys.argv) < 2 or sys.argv[1] in ['--help', '-h']:
        print_help()
        sys.exit(0)

    # Handle --latest flag
    if sys.argv[1] == '--latest':
        if len(sys.argv) < 3:
            print("Error: Output file path required with --latest")
            print("Usage: python3 export_session.py --latest <output.txt>")
            sys.exit(1)

        print("🔍 Finding most recent Claude Code session...")
        input_file = find_latest_session()
        if not input_file:
            print("❌ Error: Could not find any Claude Code session files")
            print("\nSearched in:")
            print("  - ~/.claude/projects/*/")
            print("  - ~/.config/claude/projects/*/")
            sys.exit(1)

        output_file = sys.argv[2]
        print(f"✓ Found: {input_file}")
    else:
        # Standard usage
        if len(sys.argv) < 3:
            print("Error: Both input and output file paths required")
            print("Usage: python3 export_session.py <input.jsonl> <output.txt>")
            print("       python3 export_session.py --latest <output.txt>")
            sys.exit(1)

        input_file = sys.argv[1]
        output_file = sys.argv[2]

    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"❌ Error: Input file not found: {input_file}")
        sys.exit(1)

    # Extract conversation
    print(f"📝 Extracting conversation...")
    try:
        stats = extract_conversation(input_file, output_file)

        # Print success message with statistics
        print(f"✅ Extracted conversation to {output_file}")
        print(f"\n📊 Statistics:")
        print(f"   User messages:      {stats['user_messages']}")
        print(f"   Assistant messages: {stats['assistant_messages']}")
        print(f"   Tool calls:         {stats['tool_calls']}")
        print(f"   Total lines:        {stats['total_lines']}")

        # File size
        size_bytes = os.path.getsize(output_file)
        if size_bytes > 1024 * 1024:
            size_str = f"{size_bytes / (1024 * 1024):.1f} MB"
        elif size_bytes > 1024:
            size_str = f"{size_bytes / 1024:.1f} KB"
        else:
            size_str = f"{size_bytes} bytes"
        print(f"   Output size:        {size_str}")

    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
