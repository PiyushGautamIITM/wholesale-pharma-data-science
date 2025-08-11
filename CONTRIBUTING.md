# Contributing to Wholesale Pharma Analytics

We welcome contributions to the Wholesale Pharma Analytics project! This document provides guidelines for contributing.

## 🤝 How to Contribute

### Reporting Issues
- Use GitHub Issues to report bugs or request features
- Provide detailed descriptions with steps to reproduce
- Include screenshots for UI-related issues

### Pull Requests
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 🛠 Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/wholesale-pharma-analytics.git
   cd wholesale-pharma-analytics
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   .venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run tests**
   ```bash
   python -m pytest tests/
   ```

## 📋 Code Style

- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Include type hints where appropriate

## 🧪 Testing

- Write unit tests for new features
- Ensure all tests pass before submitting PR
- Test with different data scenarios

## 📖 Documentation

- Update README.md for new features
- Add comments for complex logic
- Update docstrings for API changes

## 🎯 Areas for Contribution

### High Priority
- [ ] Advanced ML models (LSTM, XGBoost)
- [ ] Real-time data integration
- [ ] Mobile-responsive design improvements
- [ ] Performance optimization

### Medium Priority
- [ ] Additional visualization types
- [ ] Database integration (PostgreSQL/MySQL)
- [ ] API endpoints for external integration
- [ ] Automated testing suite

### Low Priority
- [ ] Dark theme support
- [ ] Multi-language support
- [ ] Enhanced export formats
- [ ] Custom dashboard layouts

## 🏷 Commit Message Guidelines

Use conventional commit format:
- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation
- `style:` for formatting
- `refactor:` for code restructuring
- `test:` for adding tests
- `chore:` for maintenance

Example:
```
feat: add customer segmentation analysis

- Implement RFM analysis
- Add customer lifetime value calculation
- Create interactive segmentation charts
```

## 🤔 Questions?

Feel free to open an issue for:
- Feature requests
- Bug reports
- General questions
- Architecture discussions

Thank you for contributing! 🙏
