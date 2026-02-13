# Contributing to AWS Bedrock Guardrails Lab

Thank you for your interest in contributing! This lab is designed to help beginners learn AWS Bedrock Guardrails, and we welcome contributions that improve the learning experience.

## How to Contribute

### Reporting Issues

If you find a bug, unclear instructions, or have suggestions:

1. Check if the issue already exists in [Issues](https://github.com/jagjitphull/bedrock-guardrails-lab/issues)
2. If not, create a new issue with:
   - Clear title describing the problem
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your environment (OS, Python version, AWS region)

### Suggesting Enhancements

We welcome suggestions for:
- Additional test cases
- Improved explanations
- New lab exercises
- Better error handling
- Documentation improvements

Create an issue with the tag `enhancement` and describe:
- What you want to add/change
- Why it would improve the lab
- How it helps beginners

### Submitting Code

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   ```bash
   # Test all scripts work
   python examples/test_guardrail.py
   python examples/banking_chatbot.py
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "Add: Brief description of what you added"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Describe what you changed and why
   - Reference any related issues
   - Wait for review

## Code Style Guidelines

### Python Code
- Follow PEP 8 style guide
- Use descriptive variable names
- Add docstrings to functions
- Keep functions focused and small
- Handle errors gracefully

**Example:**
```python
def check_guardrail(user_input, guardrail_id):
    """
    Check if user input passes guardrail checks
    
    Args:
        user_input (str): Text to validate
        guardrail_id (str): AWS guardrail identifier
        
    Returns:
        tuple: (is_safe, filtered_text, details)
    """
    try:
        # Implementation here
        pass
    except Exception as e:
        logger.error(f"Guardrail check failed: {e}")
        return False, user_input, None
```

### Documentation
- Write for complete beginners
- Use simple language
- Include examples for every concept
- Add analogies when helpful
- Break complex ideas into steps

**Good:**
```markdown
### What is a Guardrail?

Think of it like a bank's security system:
- Security doors = PII filters
- Security guards = Topic filters

**Example:**
Without guardrails: Card number 4532-1234-5678-9010 is exposed
With guardrails: Card number [CREDIT_CARD] is protected
```

**Avoid:**
```markdown
### Guardrails

Guardrails implement safety constraints via policy enforcement mechanisms.
```

## Testing

Before submitting, test:
- [ ] Scripts run without errors
- [ ] Instructions are clear
- [ ] Code works in clean environment
- [ ] Examples produce expected output
- [ ] No hardcoded credentials

## What We're Looking For

**Priority contributions:**
- More real-world banking scenarios
- Additional security test cases
- Improved error messages
- Better beginner explanations
- Screenshots/diagrams
- Video walkthroughs

**Lower priority:**
- Advanced features beyond beginner scope
- Non-banking use cases
- Major architectural changes

## Code of Conduct

Be respectful and constructive:
- ✅ "This explanation could be clearer. How about..."
- ✅ "I found a bug in line 42. Here's a fix..."
- ❌ "This code is terrible"
- ❌ Aggressive or dismissive language

## Questions?

- Open an issue with tag `question`
- Check existing issues and discussions
- Review the main README for context

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for helping make this lab better for learners! 🎓**
