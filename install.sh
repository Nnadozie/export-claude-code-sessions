#!/bin/bash
# Installation script for Export Claude Code Sessions

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALL_DIR="/usr/local/bin"
SCRIPT_NAME="export-claude-session"

echo "🎯 Export Claude Code Sessions - Installer"
echo "==========================================="
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    echo "Please install Python 3.6 or higher"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✓ Found Python $PYTHON_VERSION"

# Check if version is >= 3.6
MAJOR=$(python3 -c 'import sys; print(sys.version_info.major)')
MINOR=$(python3 -c 'import sys; print(sys.version_info.minor)')

if [ "$MAJOR" -lt 3 ] || { [ "$MAJOR" -eq 3 ] && [ "$MINOR" -lt 6 ]; }; then
    echo "❌ Error: Python 3.6 or higher required (found $PYTHON_VERSION)"
    exit 1
fi

# Make the script executable
chmod +x "$SCRIPT_DIR/export_session.py"
echo "✓ Made export_session.py executable"

# Ask for installation method
echo ""
echo "Choose installation method:"
echo "  1) System-wide (requires sudo, installs to $INSTALL_DIR)"
echo "  2) User-local (no sudo, adds to ~/.local/bin)"
echo "  3) Skip installation (just make executable)"
echo ""
read -p "Enter choice [1-3]: " choice

case $choice in
    1)
        echo ""
        echo "Installing system-wide..."
        sudo ln -sf "$SCRIPT_DIR/export_session.py" "$INSTALL_DIR/$SCRIPT_NAME"
        echo "✅ Installed to $INSTALL_DIR/$SCRIPT_NAME"
        echo ""
        echo "Usage: $SCRIPT_NAME --latest output.txt"
        ;;
    2)
        LOCAL_BIN="$HOME/.local/bin"
        mkdir -p "$LOCAL_BIN"
        ln -sf "$SCRIPT_DIR/export_session.py" "$LOCAL_BIN/$SCRIPT_NAME"
        echo "✅ Installed to $LOCAL_BIN/$SCRIPT_NAME"
        echo ""

        # Check if ~/.local/bin is in PATH
        if [[ ":$PATH:" != *":$LOCAL_BIN:"* ]]; then
            echo "⚠️  Note: $LOCAL_BIN is not in your PATH"
            echo ""
            echo "Add this line to your ~/.bashrc or ~/.zshrc:"
            echo "  export PATH=\"\$HOME/.local/bin:\$PATH\""
            echo ""
        fi

        echo "Usage: $SCRIPT_NAME --latest output.txt"
        ;;
    3)
        echo "✅ Script is executable"
        echo ""
        echo "Usage: python3 $SCRIPT_DIR/export_session.py --latest output.txt"
        ;;
    *)
        echo "Invalid choice. Exiting."
        exit 1
        ;;
esac

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Quick start:"
echo "  # Export your latest session"
if [ "$choice" == "3" ]; then
    echo "  python3 $SCRIPT_DIR/export_session.py --latest my-session.txt"
else
    echo "  $SCRIPT_NAME --latest my-session.txt"
fi
echo ""
echo "  # Get help"
if [ "$choice" == "3" ]; then
    echo "  python3 $SCRIPT_DIR/export_session.py --help"
else
    echo "  $SCRIPT_NAME --help"
fi
echo ""
echo "For more information, see README.md"
