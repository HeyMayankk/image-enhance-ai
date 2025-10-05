# Contributing to AI Room Enhancement Tool

First off, thank you for considering contributing to AI Room Enhancement Tool! 🎉

It's people like you that make this tool better for millions of users worldwide.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Style Guidelines](#style-guidelines)
- [Community](#community)

## 🤝 Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code:

- **Be respectful** and considerate in your communication
- **Be collaborative** and help others
- **Be patient** with new contributors
- **Accept constructive criticism** gracefully
- **Focus on what is best** for the community

## 🎯 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title** and description
- **Steps to reproduce** the issue
- **Expected behavior** vs actual behavior
- **Screenshots** if applicable
- **System information** (OS, Python version, etc.)
- **Error messages** or logs

**Bug Report Template:**
```markdown
## Bug Description
[Clear description of the bug]

## Steps to Reproduce
1. Go to '...'
2. Click on '....'
3. See error

## Expected Behavior
[What you expected to happen]

## Actual Behavior
[What actually happened]

## Screenshots
[If applicable]

## System Information
- OS: [e.g., Windows 11]
- Python Version: [e.g., 3.10.5]
- Browser: [e.g., Chrome 96]

## Error Logs
```
[Paste error logs here]
```
```

### Suggesting Enhancements

Enhancement suggestions are welcome! Include:

- **Clear title** and detailed description
- **Use case** - why is this enhancement needed?
- **Proposed solution** - how would it work?
- **Alternatives considered**
- **Mockups/examples** if applicable

### Your First Code Contribution

Unsure where to begin? Look for issues labeled:
- `good first issue` - Good for newcomers
- `help wanted` - Need assistance
- `beginner friendly` - Easy to tackle

### Pull Requests

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🛠️ Development Setup

### Prerequisites

- Python 3.8+
- Git
- Virtual environment tool

### Setup Steps

```bash
# 1. Fork and clone the repository
git clone https://github.com/HeyMayankk/image-enhance-ai.git
cd image-enhance-ai

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
.\venv\Scripts\Activate.ps1
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies (including dev dependencies)
pip install -r requirements.txt
pip install -r requirements-dev.txt

# 5. Run tests
pytest

# 6. Start development server
python app.py
```

### Development Tools

We use:
- **Black** for code formatting
- **Flake8** for linting
- **Pytest** for testing
- **MyPy** for type checking

```bash
# Format code
black .

# Lint code
flake8 .

# Type check
mypy .

# Run tests
pytest tests/
```

## 📝 Pull Request Process

1. **Update documentation** if needed
2. **Add tests** for new features
3. **Ensure all tests pass** (`pytest`)
4. **Update README.md** if adding features
5. **Follow code style** guidelines
6. **Write clear commit messages**

### PR Checklist

- [ ] Code follows project style guidelines
- [ ] Self-reviewed my code
- [ ] Commented code where necessary
- [ ] Updated documentation
- [ ] Added tests that prove the fix/feature works
- [ ] All tests pass locally
- [ ] No new warnings
- [ ] Updated CHANGELOG.md

### Commit Message Guidelines

Use conventional commits:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Formatting, missing semicolons, etc.
- `refactor`: Code restructuring
- `test`: Adding tests
- `chore`: Maintenance

**Examples:**
```
feat(enhancement): add HDR mode for dramatic images
fix(analyzer): resolve BLIP model loading issue
docs(readme): update installation instructions
```

## 🎨 Style Guidelines

### Python Code Style

- Follow **PEP 8** guidelines
- Use **type hints** where appropriate
- Write **docstrings** for functions/classes
- Keep functions **small and focused**
- Use **meaningful variable names**

**Example:**
```python
def enhance_image(
    input_path: str,
    output_path: str,
    enhancement_type: str = 'auto'
) -> bool:
    """
    Enhance an image using specified enhancement type.
    
    Args:
        input_path: Path to input image
        output_path: Path to save enhanced image
        enhancement_type: Type of enhancement ('auto', 'professional', etc.)
    
    Returns:
        True if successful, False otherwise
    
    Raises:
        FileNotFoundError: If input_path doesn't exist
        ValueError: If enhancement_type is invalid
    """
    # Implementation
    pass
```

### JavaScript Code Style

- Use **ES6+** syntax
- Use **const/let** instead of var
- Write **clear comments**
- Keep functions **small**

### HTML/CSS Style

- Use **semantic HTML5**
- Keep CSS **organized**
- Make it **responsive**
- Use **Bootstrap classes** where appropriate

## 🧪 Testing

### Writing Tests

```python
# tests/test_analyzer.py
import pytest
from ai_analyzer import RoomAnalyzer

def test_room_type_detection():
    analyzer = RoomAnalyzer()
    result = analyzer.analyze_room('test_images/bedroom.jpg')
    assert result['room_type'] == 'bedroom'

def test_quality_assessment():
    analyzer = RoomAnalyzer()
    result = analyzer.analyze_room('test_images/dark_room.jpg')
    assert result['quality_assessment']['brightness_level'] == 'needs adjustment'
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_analyzer.py

# Run with coverage
pytest --cov=. tests/

# Run with verbose output
pytest -v
```

## 📚 Documentation

When adding new features:

1. **Update README.md** - Add feature to features list
2. **Update USAGE.md** - Add usage instructions
3. **Add docstrings** - Document all functions/classes
4. **Update API docs** - If adding new endpoints
5. **Add examples** - Show how to use the feature

## 🌟 Feature Requests

We love feature ideas! To submit:

1. **Check existing issues** first
2. **Create detailed proposal** with:
   - Problem it solves
   - Proposed solution
   - Alternatives considered
   - Implementation ideas
3. **Label it** as `enhancement`
4. **Discuss** with maintainers

## 🐛 Bug Triage

Help us triage bugs:

1. **Reproduce** the bug
2. **Add details** if missing
3. **Add labels** (bug, critical, etc.)
4. **Suggest fixes** if you can

## 💬 Community

- **GitHub Discussions**: Ask questions, share ideas
- **GitHub Issues**: Report bugs, request features
- **Pull Requests**: Contribute code
- **Spread the word**: Star ⭐ and share the project

## 🎁 Recognition

Contributors will be:
- Listed in **CONTRIBUTORS.md**
- Thanked in release notes
- Given credit in commits
- Recognized in the community

## 📄 License

By contributing, you agree that your contributions will be licensed under the **MIT License**.

---

## 🙏 Thank You!

Every contribution makes this project better for millions of users!

**Questions?** Feel free to ask in GitHub Discussions or open an issue.

**Happy Contributing!** 🚀
