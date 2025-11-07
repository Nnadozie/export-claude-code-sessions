# ⚡ Quick Start Guide

Get your Claude Code sessions exported in 60 seconds!

## Step 1: Get the Tool

```bash
git clone https://github.com/Nnadozie/export-claude-code-sessions.git
cd export-claude-code-sessions
```

## Step 2: Run It

```bash
python3 export_session.py --latest my-session.txt
```

That's it! 🎉

## What Just Happened?

The tool:
1. 🔍 Found your most recent Claude Code session
2. 📝 Extracted all conversations and tool calls
3. 💾 Saved everything to `my-session.txt`

## View Your Export

```bash
# Quick preview
head -50 my-session.txt

# Full view
less my-session.txt

# Or open in your editor
code my-session.txt  # VS Code
vim my-session.txt   # Vim
nano my-session.txt  # Nano
```

## Common Tasks

### Export a Specific Session

```bash
# Find available sessions
ls ~/.claude/projects/*/

# Export one
python3 export_session.py \
  ~/.claude/projects/my-project/abc123.jsonl \
  output.txt
```

### Install System-Wide

```bash
./install.sh
# Choose option 1 for system-wide or 2 for user-local

# Then use anywhere:
export-claude-session --latest output.txt
```

### Get Help

```bash
python3 export_session.py --help
```

## Troubleshooting

### "Could not find any Claude Code session files"

Your sessions might be in a different location. Try:

```bash
find ~ -name "*.jsonl" | grep claude
```

### "Python 3 is not installed"

Install Python 3.6+:

```bash
# Ubuntu/Debian
sudo apt install python3

# macOS
brew install python3

# Or download from python.org
```

## Next Steps

- Read the full [README.md](README.md) for all features
- Check [examples/](examples/) for sample outputs
- See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

---

**Questions?** Open an [issue](https://github.com/Nnadozie/export-claude-code-sessions/issues)!
