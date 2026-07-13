# Contributing to GridLens

Thank you for your interest in contributing to GridLens! This document provides guidelines and instructions for contributing.

## How to Contribute

### Reporting Bugs

- Check [existing issues](https://github.com/AaronMMC/GridLens/issues) to avoid duplicates.
- Open a new issue with a clear title and description.
- Include steps to reproduce, expected behavior, and actual behavior.
- Mention your OS, Python version, and whether you're running from source or the .exe.

### Suggesting Features

- Open an issue with the "enhancement" label, or email [cardenasaaronmiguel@gmail.com](mailto:cardenasaaronmiguel@gmail.com).
- Describe the feature, its use case, and how it benefits users.

### Submitting Changes

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes.
4. Test thoroughly (run `python main.py` and verify the feature works).
5. Commit with a clear message.
6. Push and open a Pull Request.

### Code Style

- Follow PEP 8 for Python code.
- Use type hints where practical.
- Add docstrings to new functions and classes.
- Keep the dark purple/blue theme consistent in UI code.

### Testing

- Test with multiple backends if possible (Ollama, Gemini, Groq).
- Verify both source (`python main.py`) and packaged (`GridLens.exe`) modes.
- Test edge cases: empty images, corrupt PDFs, missing API keys.

## Development Setup

```bash
git clone https://github.com/AaronMMC/GridLens.git
cd GridLens
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
python main.py
```

## Building

```bash
build.bat        # CMD
build.ps1        # PowerShell
python main.py --build   # from source
```

## Code of Conduct

Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
