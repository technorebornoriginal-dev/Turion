# Contributing to Turion

Thank you for your interest in contributing to **Turion**!

## How to Contribute

1. Fork the repository and create a new branch for your change.
2. Keep changes focused and well-tested.
3. Run the test suite locally before submitting a pull request:
   ```bash
   pip install -r requirements-dev.txt
   pytest -v
   flake8 main.py test_main.py
   ```
4. Open a Pull Request describing what you changed and why.

## Ideas for Contributions

- Additional file category mappings.
- Optional config file support (e.g., custom extension rules).
- Recursive subfolder sorting flag (`--recursive`).
