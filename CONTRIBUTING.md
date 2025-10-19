# Contributing to Technical Analysis System

Thank you for your interest in contributing to the Technical Analysis System! This document provides guidelines for contributing to the project.

## 🎯 How to Contribute

### 1. Fork the Repository
- Fork the repository on GitHub
- Clone your fork locally
- Create a new branch for your feature

### 2. Development Setup
```bash
# Clone your fork
git clone https://github.com/yourusername/technical-analysis-system.git
cd technical-analysis-system

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### 3. Make Changes
- Create a new branch: `git checkout -b feature/your-feature-name`
- Make your changes
- Test your changes thoroughly
- Update documentation if needed

### 4. Submit a Pull Request
- Push your changes to your fork
- Create a pull request with a clear description
- Wait for review and feedback

## 🧪 Testing

### Running Tests
```bash
# Test the main analyzer
python3 simple_analyzer.py AAPL

# Test with different tickers
python3 simple_analyzer.py TSLA.L
python3 simple_analyzer.py RELIANCE.NS

# Test error handling
python3 simple_analyzer.py INVALID123
```

### Test Coverage
- Ensure new features are tested
- Test both success and error cases
- Verify rate limiting works correctly
- Test with different markets and periods

## 📝 Code Style

### Python Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and small

### Documentation
- Update README.md for new features
- Add docstrings to new functions
- Update usage examples
- Document any breaking changes

## 🎯 Areas for Contribution

### New Features
- Additional technical indicators
- More candlestick patterns
- Portfolio analysis
- Alert system
- Export to different formats

### Improvements
- Performance optimization
- Better error handling
- More chart types
- Mobile-friendly interface
- API improvements

### Bug Fixes
- Rate limiting issues
- Data fetching problems
- Chart rendering issues
- Error message improvements

## 🐛 Reporting Issues

### Bug Reports
When reporting bugs, please include:
- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages (if any)

### Feature Requests
When requesting features, please include:
- Use case description
- Expected functionality
- Any relevant examples
- Priority level

## 📋 Pull Request Guidelines

### Before Submitting
- [ ] Code follows project style guidelines
- [ ] Tests pass successfully
- [ ] Documentation is updated
- [ ] No breaking changes (or clearly documented)
- [ ] Commit messages are clear and descriptive

### Pull Request Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass
- [ ] Manual testing completed
- [ ] Error cases tested

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes
```

## 🎯 Development Guidelines

### Code Organization
- Keep modules focused on specific functionality
- Use clear separation of concerns
- Maintain backward compatibility
- Follow existing patterns

### Error Handling
- Provide clear error messages
- Handle edge cases gracefully
- Use appropriate exception types
- Log errors for debugging

### Performance
- Consider rate limiting
- Optimize data processing
- Minimize memory usage
- Cache results when appropriate

## 📞 Getting Help

### Questions
- Check existing issues first
- Use GitHub discussions for questions
- Be specific about your use case
- Provide relevant code examples

### Community
- Be respectful and helpful
- Follow the code of conduct
- Help others when possible
- Share knowledge and experience

## 🎉 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- GitHub contributors page
- Project documentation

Thank you for contributing to the Technical Analysis System! 🚀
