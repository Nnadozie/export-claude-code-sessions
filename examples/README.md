# Examples

This directory contains example session files and outputs to demonstrate the export tool.

## Running Examples

```bash
# Export the sample session
python3 ../export_session.py sample-session.jsonl sample-output.txt

# Compare with the expected output
diff sample-output.txt expected-output.txt
```

## Files

- `sample-session.jsonl` - A minimal Claude Code session (sanitized)
- `expected-output.txt` - The expected formatted output
- `README.md` - This file

## Creating Your Own Examples

If you have interesting sessions you'd like to share (with sensitive info removed):

1. Export your session: `python3 export_session.py your-session.jsonl output.txt`
2. Sanitize any personal/sensitive information
3. Submit via PR to help others!
