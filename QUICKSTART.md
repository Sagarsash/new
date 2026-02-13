# 🚀 Quick Start Guide

**Want to get started immediately?** Follow these steps!

---

## ⚡ 5-Minute Setup

### 1. Clone the Repository
```bash
git clone https://github.com/jagjitphull/bedrock-guardrails-lab.git
cd bedrock-guardrails-lab
```

### 2. Run Setup Wizard
```bash
python3 setup_wizard.py
```

The wizard will automatically:
- ✅ Check your Python version
- ✅ Verify AWS CLI
- ✅ Configure credentials
- ✅ Create virtual environment
- ✅ Install all dependencies
- ✅ Verify Bedrock access

### 3. Activate Virtual Environment
```bash
# Mac/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

**You're ready!** 🎉

---

## 🎯 Your First Guardrail (15 Minutes)

### 1. Enable Bedrock in AWS Console

1. Go to: https://console.aws.amazon.com
2. Search for "Bedrock"
3. Click **"Model access"** (left sidebar)
4. Click **"Manage model access"**
5. Enable **"Claude 3.5 Sonnet v2"**
6. Click **"Request model access"**
7. Wait 2-3 minutes ⏱️

### 2. Create Your Guardrail

1. In Bedrock Console, click **"Guardrails"**
2. Click **"Create guardrail"**
3. Name: `my-first-guardrail`
4. Add PII filters:
   - ✅ Credit Card (ANONYMIZE input, BLOCK output)
   - ✅ SSN (ANONYMIZE input, BLOCK output)
   - ✅ Email (ANONYMIZE both)
5. Add denied topic:
   - Name: `investment-advice`
   - Definition: "Giving stock or investment recommendations"
6. Set content filters to MEDIUM
7. Click **"Create guardrail"**

### 3. Copy Your Guardrail ID

After creation, you'll see:
```
Guardrail ID: abc123xyz789
```

**Save this!** You'll need it for the code.

---

## 🧪 Test It Works (5 Minutes)

### 1. Update Test Script

Open `examples/test_guardrail.py`

Find this line:
```python
GUARDRAIL_ID = "your-guardrail-id-here"
```

Replace with your actual ID:
```python
GUARDRAIL_ID = "abc123xyz789"  # Your ID here
```

### 2. Run Tests

```bash
python examples/test_guardrail.py
```

**You should see:**
```
🧪 Running Guardrail Tests

============================================================
Testing Input: My credit card is 4532-1234-5678-9010
============================================================
❌ BLOCKED by guardrail!
Filtered text: My credit card is [CREDIT_CARD]

✅ Test passed!
```

---

## 💬 Build Your Chatbot (10 Minutes)

### 1. Update Chatbot Script

Open `examples/banking_chatbot.py`

Replace the Guardrail ID:
```python
GUARDRAIL_ID = "abc123xyz789"  # Your ID
```

### 2. Run Chatbot

```bash
python examples/banking_chatbot.py
```

### 3. Try These Inputs

```
You: What are your business hours?
→ Should respond normally

You: My card 4532-1234-5678-9010 isn't working
→ Should hide the card number

You: Should I buy Bitcoin?
→ Should block investment advice

You: quit
→ Exits
```

**🎉 You did it!** You have a working secure AI chatbot!

---

## 📚 What's Next?

### Complete the Full Labs

The full README has 7 comprehensive labs:
1. **Lab 1:** Understanding Guardrails (concepts)
2. **Lab 2:** Create First Guardrail (AWS Console)
3. **Lab 3:** Test in Console (validation)
4. **Lab 4:** Python Integration (coding basics)
5. **Lab 5:** Build Chatbot (full implementation)
6. **Lab 6:** Advanced Testing (security suite)
7. **Lab 7:** Production Deployment (enterprise-ready)

[Start the full labs →](README.md#lab-exercises)

### Explore Examples

```bash
cd examples/
ls
```

**Available:**
- `test_guardrail.py` - Basic testing
- `banking_chatbot.py` - Interactive chatbot
- More examples in the full labs!

### Customize for Your Use Case

**Banking isn't your domain?** Modify the guardrail for:
- Healthcare (HIPAA compliance)
- E-commerce (customer data protection)
- HR (employee information security)
- Education (student privacy)

---

## 🆘 Having Issues?

### Common Problems

**"Access Denied"**
```bash
aws configure
# Re-enter your AWS credentials
```

**"Module not found"**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**"Guardrail not found"**
- Double-check your Guardrail ID
- Make sure it's in ap-south-1 region
- Verify it exists in AWS Console

**More help:**
- [FAQ](docs/FAQ.md)
- [Troubleshooting in README](README.md#troubleshooting)
- [Open an issue](https://github.com/jagjitphull/bedrock-guardrails-lab/issues)

---

## 💡 Pro Tips

### 1. Use the Console First
Test everything in AWS Console before coding. It's visual and immediate!

### 2. Start Simple
- Begin with one PII type
- Add one denied topic
- Test thoroughly
- Then add more

### 3. Keep Notes
Document:
- Your Guardrail ID
- What works/doesn't work
- Test results
- Questions for later

### 4. Experiment!
Try:
- Different PII combinations
- Various denied topics
- Edge cases
- Your own test scenarios

---

## 📊 Quick Reference

### Essential Commands

```bash
# Setup
python3 setup_wizard.py
source venv/bin/activate

# Run scripts
python examples/test_guardrail.py
python examples/banking_chatbot.py

# AWS
aws configure
aws sts get-caller-identity
aws bedrock list-foundation-models --region ap-south-1

# Get help
python script.py --help
```

### Important Files

```
bedrock-guardrails-lab/
├── README.md              # Full lab guide
├── QUICKSTART.md          # This file
├── requirements.txt       # Dependencies
├── setup_wizard.py        # Auto setup
├── config.json.template   # Configuration
└── examples/              # Code examples
    ├── test_guardrail.py
    └── banking_chatbot.py
```

### Key Concepts

| Term | Meaning |
|------|---------|
| Guardrail | Safety rules for AI |
| PII | Personally Identifiable Information |
| ANONYMIZE | Replace with placeholder |
| BLOCK | Stop the message |
| Bedrock | AWS's AI service |
| Claude | The AI model we use |

---

## 🎯 Success Checklist

- [ ] Repository cloned
- [ ] Setup wizard completed
- [ ] Virtual environment activated
- [ ] AWS credentials configured
- [ ] Bedrock access enabled
- [ ] Guardrail created
- [ ] Guardrail ID saved
- [ ] Test script runs successfully
- [ ] Chatbot responds correctly
- [ ] PII gets anonymized
- [ ] Denied topics get blocked

**All checked?** You're ready for the full labs! 🚀

---

**Time spent:** ~30 minutes  
**What you built:** Secure AI banking assistant  
**What you learned:** AWS Bedrock, Guardrails, Python, AI safety  

**Pretty awesome for 30 minutes! 🎉**

---

Need more detail? → [Full README](README.md)  
Have questions? → [FAQ](docs/FAQ.md)  
Want to contribute? → [CONTRIBUTING](CONTRIBUTING.md)
