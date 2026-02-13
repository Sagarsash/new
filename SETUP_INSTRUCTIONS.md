# 🚀 GitHub Repository Setup Instructions

## For Repository Owner (jagjitphull)

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `bedrock-guardrails-lab`
3. Description: `Hands-on lab for AWS Bedrock Guardrails - Build secure AI banking assistants with PII protection, topic filtering, and prompt injection prevention`
4. Public ✅
5. **Do NOT initialize with README** (we have our own)
6. Click "Create repository"

### Step 2: Upload Files

**Option A: Command Line (Recommended)**

```bash
# Navigate to the repository folder
cd bedrock-guardrails-lab

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Complete AWS Bedrock Guardrails lab"

# Add remote
git remote add origin https://github.com/jagjitphull/bedrock-guardrails-lab.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Option B: GitHub Desktop**

1. Open GitHub Desktop
2. File → Add Local Repository
3. Choose the `bedrock-guardrails-lab` folder
4. Click "Publish repository"
5. Make sure it's public
6. Click "Publish"

**Option C: GitHub Web Interface**

1. Go to your new repository
2. Click "uploading an existing file"
3. Drag and drop all files
4. Commit changes

### Step 3: Verify Repository

Visit: `https://github.com/jagjitphull/bedrock-guardrails-lab`

You should see:
- ✅ README.md displaying
- ✅ All folders and files
- ✅ Nice formatting with badges

### Step 4: Configure Repository Settings

1. Go to **Settings** tab
2. **General** section:
   - Features: Enable Issues ✅
   - Features: Enable Discussions ✅ (optional)

3. **About** section (top right of main page):
   - Description: "Hands-on lab for AWS Bedrock Guardrails"
   - Website: (leave blank)
   - Topics: Add tags:
     - `aws`
     - `bedrock`
     - `guardrails`
     - `langchain`
     - `python`
     - `ai`
     - `security`
     - `banking`
     - `tutorial`
     - `beginners`

4. **Save changes**

### Step 5: Create Initial Issues (Optional)

Help students by creating some starter issues:

**Issue 1: Welcome & Getting Started**
```markdown
Title: 👋 Welcome! Start Here

Body:
Welcome to the AWS Bedrock Guardrails Lab!

**New here?**
1. Read the [README](README.md)
2. Follow [QUICKSTART](QUICKSTART.md) for 5-minute setup
3. Check [FAQ](docs/FAQ.md) for common questions

**Have questions?**
- Open an issue
- Be specific about your problem
- Include error messages
- Mention which lab you're on

**Want to contribute?**
Read [CONTRIBUTING.md](CONTRIBUTING.md)

Happy learning! 🎓
```

**Issue 2: Report Issues Here**
```markdown
Title: 🐛 Bug Reports & Issues

Body:
Found a bug or issue? Report it here!

**Please include:**
- Which lab/step you're on
- What you expected to happen
- What actually happened
- Error messages (if any)
- Your environment (OS, Python version, AWS region)

**Example:**
"Lab 4, Step 2: Getting 'Access Denied' error when running test_guardrail.py. 
I'm on Windows 10, Python 3.9, ap-south-1 region."
```

### Step 6: Share With Students

**For Students:**

Repository URL:
```
https://github.com/jagjitphull/bedrock-guardrails-lab
```

**Quick start command:**
```bash
git clone https://github.com/jagjitphull/bedrock-guardrails-lab.git
cd bedrock-guardrails-lab
python3 setup_wizard.py
```

---

## For Students

### How to Use This Repository

**1. Clone the Repository**
```bash
git clone https://github.com/jagjitphull/bedrock-guardrails-lab.git
cd bedrock-guardrails-lab
```

**2. Run Setup**
```bash
python3 setup_wizard.py
```

**3. Follow the Labs**
- Read [README.md](README.md) for complete labs
- Or [QUICKSTART.md](QUICKSTART.md) for fast track

**4. Get Help**
- Check [FAQ](docs/FAQ.md)
- Open an issue
- Ask questions

### What's Included

```
bedrock-guardrails-lab/
├── README.md              # Main lab guide
├── QUICKSTART.md          # 5-minute start
├── setup_wizard.py        # Automated setup
├── requirements.txt       # Dependencies
├── examples/              # Code examples
│   ├── test_guardrail.py
│   └── banking_chatbot.py
└── docs/                  # Documentation
    ├── FAQ.md
    └── STRUCTURE.md
```

### First Time Setup

```bash
# 1. Clone
git clone https://github.com/jagjitphull/bedrock-guardrails-lab.git
cd bedrock-guardrails-lab

# 2. Setup
python3 setup_wizard.py

# 3. Activate environment
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# 4. Start learning!
# Follow README.md
```

---

## Repository Maintenance

### Updating the Repository

```bash
# Make changes to files
git add .
git commit -m "Description of changes"
git push origin main
```

### Creating Releases

1. Go to repository page
2. Click "Releases" (right sidebar)
3. Click "Create a new release"
4. Tag: `v1.0.0`
5. Title: `v1.0 - Initial Release`
6. Description:
   ```markdown
   # AWS Bedrock Guardrails Lab v1.0
   
   Initial release of the comprehensive hands-on lab.
   
   ## Features
   - 7 complete lab modules
   - Banking AI use case
   - Beginner-friendly instructions
   - Production-ready examples
   
   ## What's Included
   - Setup automation
   - Example code
   - Comprehensive documentation
   - FAQ and troubleshooting
   
   **Start here:** [README.md](README.md)
   ```
7. Click "Publish release"

### Monitoring Issues

1. Enable email notifications
2. Respond to issues within 24-48 hours
3. Label issues appropriately:
   - `bug` - Something isn't working
   - `question` - Need help/clarification
   - `enhancement` - Suggestion for improvement
   - `documentation` - Docs need updating

---

## Tips for Success

### For Repository Owner

✅ **Do:**
- Respond to issues promptly
- Keep documentation updated
- Add helpful examples
- Welcome contributions
- Test changes before pushing

❌ **Don't:**
- Commit secrets or credentials
- Ignore issues
- Make breaking changes without notice
- Forget to update version numbers

### For Students

✅ **Do:**
- Read the README first
- Follow setup instructions
- Ask questions
- Report bugs
- Share your success

❌ **Don't:**
- Skip the setup wizard
- Commit your config.json
- Share AWS credentials
- Get discouraged by errors

---

## Need Help?

**Repository Owner Issues:**
- GitHub documentation: https://docs.github.com
- Git tutorial: https://git-scm.com/docs/gittutorial

**Student Issues:**
- Open an issue in the repository
- Check FAQ.md
- Review troubleshooting guide

---

## Repository Statistics

Track your impact:

- **Stars:** See who finds it helpful
- **Forks:** See who's building on it
- **Issues:** Track problems and questions
- **Pull Requests:** Review contributions

**View at:** `https://github.com/jagjitphull/bedrock-guardrails-lab/insights`

---

## Badges for README

Already included in README.md:

![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-FF9900?style=flat&logo=amazon-aws)
![Python 3.8+](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-0.3.0-00ADD8?style=flat)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

Add more:
![GitHub stars](https://img.shields.io/github/stars/jagjitphull/bedrock-guardrails-lab)
![GitHub forks](https://img.shields.io/github/forks/jagjitphull/bedrock-guardrails-lab)
![GitHub issues](https://img.shields.io/github/issues/jagjitphull/bedrock-guardrails-lab)

---

## Success Metrics

**Repository is successful when:**
- ✅ 100+ stars
- ✅ Active issues/discussions
- ✅ Pull requests from community
- ✅ Positive feedback
- ✅ Students completing labs
- ✅ Forks for customization

---

**Your repository is ready! 🎉**

**Share it:** https://github.com/jagjitphull/bedrock-guardrails-lab
