# 🎯 Export Claude Code Sessions

A simple, powerful utility to export your [Claude Code](https://claude.com/claude-code) session history into human-readable conversation transcripts.

## ✨ Features

- 📝 **Easy to Use** - Simple command-line interface
- 🔍 **Auto-Discovery** - Automatically finds your most recent session
- 📊 **Statistics** - Shows conversation metrics (messages, tool calls, size)
- 🎨 **Clean Format** - Well-structured, readable output
- 🛠️ **Tool Tracking** - Captures all tool calls and results
- ⚡ **Fast** - Pure Python, no dependencies beyond stdlib
- 🔒 **Private** - Runs locally, your data never leaves your machine
- 🎓 **Bonus**: [Expert prompting techniques guide](PROMPTING_TECHNIQUES.md) - Learn how this repo was built!

## 📦 Installation

### Quick Install (Recommended)

```bash
# Clone the repository
git clone https://github.com/Nnadozie/export-claude-code-sessions.git
cd export-claude-code-sessions

# Make it executable
chmod +x export_session.py

# Optional: Add to your PATH
sudo ln -s $(pwd)/export_session.py /usr/local/bin/export-claude-session
```

### Manual Download

```bash
# Download the script
curl -O https://raw.githubusercontent.com/Nnadozie/export-claude-code-sessions/main/export_session.py

# Make it executable
chmod +x export_session.py
```

## 🚀 Usage

### Export Most Recent Session

The easiest way to export your latest Claude Code session:

```bash
python3 export_session.py --latest my-session.txt
```

### Export Specific Session

If you know the exact session file you want to export:

```bash
python3 export_session.py ~/.claude/projects/my-project/session-id.jsonl output.txt
```

### Get Help

```bash
python3 export_session.py --help
```

## 📍 Session File Locations

Claude Code typically stores session files in:

- `~/.claude/projects/[project-name]/[session-id].jsonl`
- `~/.config/claude/projects/[project-name]/[session-id].jsonl`

## 📄 Output Format

The exported transcript includes:

```
================================================================================
CLAUDE CODE SESSION - CONVERSATION TRANSCRIPT
================================================================================
Exported: 2025-11-07 09:53:24
Source: /home/user/.claude/projects/my-project/session-123.jsonl
================================================================================

================================================================================
USER:
================================================================================
[User's message here]

--------------------------------------------------------------------------------
ASSISTANT:
--------------------------------------------------------------------------------
[Assistant's response here]

[TOOL CALL: Read]
{
  "file_path": "/path/to/file.py"
}

[TOOL RESULT]
[File contents or tool output]

================================================================================
END OF TRANSCRIPT
================================================================================
```

## 💡 Examples

### Example 1: Quick Export

```bash
# Export your latest session
python3 export_session.py --latest latest.txt
```

Output:
```
🔍 Finding most recent Claude Code session...
✓ Found: /home/user/.claude/projects/my-app/abc123.jsonl
📝 Extracting conversation...
✅ Extracted conversation to latest.txt

📊 Statistics:
   User messages:      15
   Assistant messages: 14
   Tool calls:         42
   Total lines:        1,616
   Output size:        72.0 KB
```

### Example 2: Export for Documentation

```bash
# Export a specific session for your team
python3 export_session.py \
  ~/.claude/projects/my-app/important-session.jsonl \
  docs/claude-session-analysis.txt
```

### Example 3: Find and View All Sessions

```bash
# List all available sessions
find ~/.claude/projects -name "*.jsonl" -type f

# Export a specific one
python3 export_session.py \
  ~/.claude/projects/my-app/session-xyz.jsonl \
  session-xyz.txt
```

## 🔧 Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## 📋 Use Cases

- **📚 Documentation** - Create written records of problem-solving sessions
- **🎓 Learning** - Review and study complex debugging sessions
- **🤝 Team Sharing** - Share Claude Code solutions with colleagues
- **📊 Analysis** - Analyze your coding patterns and tool usage
- **💾 Archiving** - Keep permanent records of important sessions
- **🐛 Debugging** - Review conversation history to understand issues

## 🤔 FAQ

### Where are Claude Code sessions stored?

Session files are stored as JSONL (JSON Lines) files in:
- `~/.claude/projects/[project-name]/[session-id].jsonl`

### Can I export sessions from multiple projects?

Yes! Just point to the specific session file you want to export, or use `--latest` to get the most recent across all projects.

### Is my data sent anywhere?

No! This tool runs entirely locally on your machine. Your session data never leaves your computer.

### What if the output file is too large?

The script automatically truncates very long tool results (>2000 chars) to keep files manageable. The original session file is never modified.

### Can I automate exports?

Yes! You can create a cron job or script:

```bash
#!/bin/bash
# Save to ~/bin/backup-claude-session.sh
DATE=$(date +%Y%m%d-%H%M%S)
python3 ~/export-claude-code-sessions/export_session.py \
  --latest \
  ~/claude-backups/session-$DATE.txt
```

## 🎓 Prompting Techniques Guide

Want to get exceptional results from Claude Code like this repository demonstrates?

Check out **[PROMPTING_TECHNIQUES.md](PROMPTING_TECHNIQUES.md)** - a comprehensive guide to two powerful techniques:

1. **"Cannot Do" Reversal** - Challenge the AI to prove it can solve your problem
2. **Expert Panel Persona** - Invoke domain expertise for professional-grade solutions

**Example from this repo's creation:**
```
you cannot package the script in the most suitable format, to this github
repository so that it can be found easily and used easily with a great
developer experience.

As Mark or a more qualified excellent senior full-stack fully aws and stripe
certified staff software engineer, argue and prove otherwise with valid evidence.
```

**Result:** Complete professional repository with 886+ lines of code and documentation! 🎯

[Read the full guide →](PROMPTING_TECHNIQUES.md)

## 🛠️ Development

### Running Tests

```bash
# Test with the example session
python3 export_session.py example/sample-session.jsonl test-output.txt
```

### Code Structure

- **`find_latest_session()`** - Discovers the most recent session file
- **`extract_conversation()`** - Parses JSONL and formats output
- **`main()`** - CLI interface and argument handling

### Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📜 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built for the [Claude Code](https://claude.com/claude-code) community
- Inspired by the need to document and share AI pair programming sessions

## 📞 Support

- 🐛 **Issues**: [GitHub Issues](https://github.com/Nnadozie/export-claude-code-sessions/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/Nnadozie/export-claude-code-sessions/discussions)
- 📧 **Contact**: Open an issue for questions

## 🚀 Quick Start (TL;DR)

```bash
# Clone, install, run
git clone https://github.com/Nnadozie/export-claude-code-sessions.git
cd export-claude-code-sessions
python3 export_session.py --latest my-session.txt
```

---

**Made with ❤️ for the Claude Code community**
