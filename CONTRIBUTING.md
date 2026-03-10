# Contributing to Movie Magic

Thank you for your interest in contributing to Movie Magic!

## How to Contribute

### Reporting Bugs

Before creating a bug report, check the issue list to avoid duplicates.

**Good bug reports include:**
- Clear, descriptive title
- Exact steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots (if applicable)
- Environment information

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues.

**Good enhancement suggestions include:**
- Clear use case
- Proposed implementation (if applicable)
- Benefits and drawbacks
- Possible alternative solutions

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/AmazingFeature`
3. Make your changes
4. Write or update tests
5. Commit with clear messages: `git commit -m 'Add AmazingFeature'`
6. Push to your fork: `git push origin feature/AmazingFeature`
7. Open a Pull Request

## Development Setup

```bash
# See DEVELOPMENT.md for detailed setup instructions
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Code Standards

### Python
- Follow PEP 8
- Use type hints
- Write docstrings
- Keep functions small and focused

### JavaScript
- Use modern ES6+ features
- Comment complex logic
- Use meaningful variable names

### HTML/CSS
- Use semantic HTML5
- Follow CSS conventions
- Use CSS variables

## Commit Messages

- Use present tense: "Add feature" not "Added feature"
- Use imperative mood: "Move cursor to..." not "Moves cursor to..."
- Limit first line to 72 characters
- Reference issues when applicable: "Fixes #123"

## Testing

- Write tests for new features
- Update existing tests when modifying code
- Run tests before submitting PR

```bash
pytest
pytest --cov=app
```

## Documentation

- Update README.md for major changes
- Add docstrings to functions
- Update API.md for endpoint changes
- Add comments for complex logic

## Questions?

- Check existing documentation
- Review similar pull requests
- Open a discussion issue
- Email the team

---

Thank you for contributing to Movie Magic! 🎬
