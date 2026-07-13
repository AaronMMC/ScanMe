# Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| 1.0.x   | Yes                |
| < 1.0   | No                 |

## Reporting a Vulnerability

If you discover a security vulnerability within GridLens, please send an email to **Aaron Miguel Cardenas** at [cardenasaaronmiguel@gmail.com](mailto:cardenasaaronmiguel@gmail.com) or via [GitHub Issues](https://github.com/AaronMMC/GridLens/issues). All security vulnerabilities will be promptly addressed.

Please include the following information in your report:

- Type of vulnerability (e.g. buffer overflow, code injection, etc.)
- Full paths of source file(s) related to the vulnerability
- The location of the affected source code (tag/branch/commit or direct URL)
- Any special configuration required to reproduce the issue
- Step-by-step instructions to reproduce the issue
- Proof-of-concept or exploit code (if possible)
- Impact of the issue, including how an attacker might exploit it

## Security Best Practices for Users

- **API Keys**: Never share your API keys. GridLens stores them locally in a `.env` file on your machine only. They are never sent to any server other than the AI provider you configured (Anthropic, Google, Groq, or Ollama).
- **Local Processing**: If you use Ollama, all data stays entirely on your machine with no external network calls.
- **Cloud Backends**: When using Claude, Gemini, or Groq, your image data is transmitted to the respective AI provider's API for processing. Refer to the [Privacy Policy](PRIVACY.md) for details.
- **Updates**: Always use the latest version of GridLens to benefit from security patches.
- **Installation**: Only download GridLens from the [official GitHub repository](https://github.com/AaronMMC/GridLens).

## Dependency Security

GridLens relies on third-party Python packages. Dependencies are listed in `requirements.txt` and should be kept up to date. Users are encouraged to run:

```bash
pip install --upgrade -r requirements.txt
```

to ensure they have the latest security patches for all dependencies.
