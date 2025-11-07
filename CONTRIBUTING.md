# Contributing to Export Claude Code Sessions

First off, thank you for considering contributing to this project! 🎉

## Code of Conduct

Be respectful, inclusive, and collaborative. We're here to build something useful for the community.

## How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Exact steps to reproduce**
- **Expected vs actual behavior**
- **Python version** (`python3 --version`)
- **OS and version**
- **Session file info** (size, structure - sanitize sensitive data!)

### ✨ Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear use case** - What problem does this solve?
- **Proposed solution** - How would it work?
- **Alternatives considered** - What other approaches did you think about?
- **Examples** - Mock usage examples

### 🔧 Pull Requests

1. **Fork the repo** and create your branch from `main`
2. **Follow the existing code style**
   - Use 4 spaces for indentation
   - Follow PEP 8 where sensible
   - Add docstrings to functions
3. **Test your changes**
   - Run the script with various session files
   - Test edge cases (empty files, corrupted JSONL, etc.)
4. **Update documentation**
   - Update README.md if you add features
   - Add examples for new functionality
5. **Write a clear commit message**
   - Use present tense ("Add feature" not "Added feature")
   - Reference issues and PRs
6. **Submit the PR**
   - Fill out the PR template
   - Link related issues

## Development Setup

```bash
# Clone your fork
git clone git@github.com:YOUR_USERNAME/export-claude-code-sessions.git
cd export-claude-code-sessions

# Make the script executable
chmod +x export_session.py

# Test it
python3 export_session.py --help
```

## Testing

Currently, testing is manual. Run the script with:

```bash
# Test with your own session
python3 export_session.py --latest test-output.txt

# Test with specific file
python3 export_session.py ~/.claude/projects/test/session.jsonl output.txt

# Test error handling
python3 export_session.py nonexistent.jsonl output.txt  # Should fail gracefully
```

## Code Style

- **Readability first** - Code should be self-documenting
- **Comments for why, not what** - Good variable names over comments
- **Functions should do one thing** - Keep them focused
- **Avoid premature optimization** - Clarity over cleverness

## Project Structure

```
export-claude-code-sessions/
├── export_session.py      # Main script
├── README.md              # User documentation
├── CONTRIBUTING.md        # This file
├── LICENSE                # MIT License
├── requirements.txt       # Dependencies (none currently)
├── install.sh            # Installation script
└── .gitignore            # Git ignore patterns
```

## Feature Ideas

Here are some features that would be great additions:

- **Filtering** - Export only specific date ranges or message types
- **Formatting options** - Markdown, HTML, or JSON output
- **Statistics report** - Detailed analysis of tool usage
- **Batch export** - Export all sessions at once
- **Search** - Find sessions containing specific text
- **Web viewer** - HTML output with navigation
- **Privacy mode** - Auto-redact sensitive information

## Questions?

Open an issue with the "question" label or start a discussion!

## Recognition

Contributors will be recognized in the README and release notes. Thank you! 🙏
