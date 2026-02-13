# Repository Structure

This document explains the organization of files in this repository.

```
bedrock-guardrails-lab/
│
├── 📄 README.md                      # Main lab guide (start here!)
├── 🚀 QUICKSTART.md                  # 5-minute quick start
├── 🤝 CONTRIBUTING.md                # How to contribute
├── 📜 LICENSE                        # MIT License
├── 🔧 setup_wizard.py                # Automated setup script
├── 📦 requirements.txt               # Python dependencies
├── ⚙️  config.json.template          # Configuration template
├── 🚫 .gitignore                     # Git ignore rules
│
├── 📁 examples/                      # Example scripts from labs
│   ├── test_guardrail.py            # Lab 4: Basic testing
│   ├── banking_chatbot.py           # Lab 5: Chatbot
│   ├── advanced_tests.py            # Lab 6: Security testing
│   └── production_assistant.py      # Lab 7: Production code
│
├── 📁 docs/                          # Additional documentation
│   ├── FAQ.md                       # Frequently asked questions
│   ├── ARCHITECTURE.md              # System architecture
│   ├── SECURITY.md                  # Security best practices
│   └── TROUBLESHOOTING.md           # Detailed troubleshooting
│
├── 📁 tests/                         # Test suite
│   ├── test_setup.py                # Setup verification
│   ├── test_guardrails.py           # Guardrail tests
│   └── test_integration.py          # Integration tests
│
└── 📁 assets/                        # Images and diagrams
    ├── architecture.png             # System architecture
    ├── guardrail-flow.png           # How guardrails work
    └── screenshots/                 # AWS Console screenshots
```

---

## File Descriptions

### Root Files

#### README.md
**The main lab guide** - Start here if you're learning!
- Complete hands-on labs (7 modules)
- Step-by-step instructions
- Code examples
- Troubleshooting

**When to read:** First time using this repo

#### QUICKSTART.md
**Get started in 5 minutes** - For experienced developers
- Minimal setup steps
- Quick examples
- Fast track to working code

**When to read:** If you're already familiar with AWS/Python

#### CONTRIBUTING.md
**Contribution guidelines** - For contributors
- How to report issues
- Code style guidelines
- Pull request process

**When to read:** Want to improve the lab

#### LICENSE
**MIT License** - Legal stuff
- Free to use, modify, distribute
- No warranty

#### setup_wizard.py
**Automated setup script**
- Checks Python version
- Installs dependencies
- Configures AWS
- Verifies everything works

**Run:** `python3 setup_wizard.py`

#### requirements.txt
**Python dependencies**
- boto3 (AWS SDK)
- langchain (AI framework)
- Other required packages

**Install:** `pip install -r requirements.txt`

#### config.json.template
**Configuration template**
- Copy to `config.json`
- Add your Guardrail ID
- Update AWS region if needed

**Don't commit `config.json`** (contains your IDs)

---

### examples/ Directory

Contains all the code you'll create during the labs.

#### test_guardrail.py
**From Lab 4: Python Integration**
- Basic guardrail testing
- Multiple test cases
- Simple, beginner-friendly

**Run:** `python examples/test_guardrail.py`

#### banking_chatbot.py
**From Lab 5: Build a Chatbot**
- Interactive chatbot
- Input/output guardrails
- Conversation management

**Run:** `python examples/banking_chatbot.py`

#### advanced_tests.py
**From Lab 6: Advanced Testing**
- 50+ security test cases
- Automated reporting
- Comprehensive coverage

**Run:** `python examples/advanced_tests.py`

#### production_assistant.py
**From Lab 7: Production Deployment**
- Enterprise-ready code
- Logging and metrics
- Configuration management
- Error handling

**Run:** `python examples/production_assistant.py`

---

### docs/ Directory

Additional documentation for deeper understanding.

#### FAQ.md
**Frequently Asked Questions**
- Common issues and solutions
- Learning tips
- Cost questions
- AWS account help

**Read when:** You have questions

#### ARCHITECTURE.md
**System architecture**
- How components work together
- Data flow diagrams
- Design decisions

**Read when:** Want to understand the big picture

#### SECURITY.md
**Security best practices**
- PII handling
- Access control
- Compliance considerations
- Audit logging

**Read when:** Preparing for production

#### TROUBLESHOOTING.md
**Detailed troubleshooting**
- Step-by-step debugging
- Error message explanations
- Solutions for edge cases

**Read when:** Something's not working

---

### tests/ Directory

Automated tests for the lab (optional, for contributors).

#### test_setup.py
Verifies:
- Python version
- AWS credentials
- Required packages
- Bedrock access

#### test_guardrails.py
Tests:
- PII detection
- Topic filtering
- Prompt injection
- Edge cases

#### test_integration.py
End-to-end tests:
- Full chatbot flow
- Multiple conversations
- Error scenarios

**Run all:** `pytest tests/`

---

### assets/ Directory

Visual aids and diagrams.

#### architecture.png
System architecture diagram showing:
- User → Guardrail → AI → Guardrail → User
- AWS services used
- Data flow

#### guardrail-flow.png
Detailed flow of how guardrails work:
- Input checking
- PII detection
- Topic filtering
- Output validation

#### screenshots/
AWS Console screenshots for:
- Creating guardrails
- Configuring PII filters
- Testing in console
- Viewing metrics

---

## Navigation Guide

### I want to...

**Learn from scratch**
→ Start with [README.md](README.md)

**Get started quickly**
→ Read [QUICKSTART.md](QUICKSTART.md)

**Fix an issue**
→ Check [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)

**Understand a concept**
→ See [docs/FAQ.md](docs/FAQ.md)

**Contribute**
→ Read [CONTRIBUTING.md](CONTRIBUTING.md)

**Deploy to production**
→ Review [docs/SECURITY.md](docs/SECURITY.md)

**Run tests**
→ Execute `pytest tests/`

---

## File Workflow

### For Learners

```
1. README.md (understand what you'll build)
2. setup_wizard.py (set up environment)
3. README.md Labs 1-7 (hands-on learning)
4. examples/*.py (run and modify code)
5. docs/FAQ.md (when you have questions)
```

### For Contributors

```
1. CONTRIBUTING.md (understand guidelines)
2. Fork repository
3. Create feature branch
4. Make changes
5. Run tests/ (verify changes work)
6. Submit pull request
```

### For Instructors

```
1. README.md (review curriculum)
2. examples/*.py (preview exercises)
3. Fork and customize for your class
4. Add institution-specific content
5. Share with students
```

---

## Important Notes

### Files to Commit
✅ Source code (*.py)
✅ Documentation (*.md)
✅ Templates (*.template)
✅ Requirements (requirements.txt)

### Files NOT to Commit
❌ config.json (contains your IDs)
❌ .env (contains secrets)
❌ venv/ (virtual environment)
❌ *.log (log files)
❌ __pycache__/ (Python cache)

All handled by `.gitignore`!

---

## Version History

- **v1.0** (2025-02-08) - Initial release
  - 7 comprehensive labs
  - Banking use case
  - Beginner-friendly

---

**Questions about the structure?** Open an issue!

**Want to suggest changes?** Read [CONTRIBUTING.md](CONTRIBUTING.md)
