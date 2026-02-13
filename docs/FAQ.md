# Frequently Asked Questions (FAQ)

## General Questions

### What is this lab about?
This lab teaches you how to secure AI banking applications using AWS Bedrock Guardrails. You'll learn to protect sensitive data (PII), block unauthorized topics, and prevent security attacks.

### Do I need prior experience?
No! This lab is designed for complete beginners. We assume you know:
- ✅ How to use a computer
- ✅ Basic English
- ❌ Nothing else!

### How long does it take?
- **Quick start:** 1 hour (Labs 1-3)
- **Full lab:** 2-3 hours (all 7 labs)
- **Can be done over multiple days**

### How much does it cost?
- **Total:** ~$0.50 for the entire lab
- AWS Free Tier covers most services
- We include billing alerts to protect you

---

## Setup Questions

### Q: Do I need an AWS account?
**A:** Yes, but it's free to create! We walk you through the entire process in Lab 0.

### Q: Will I be charged during setup?
**A:** No, creating an AWS account is free. You'll only be charged when you use services, and this lab costs less than $1.

### Q: What if I don't have a credit card?
**A:** AWS requires a credit card for verification, but you can set up billing alerts to prevent charges above $0. Some regions accept debit cards.

### Q: I'm getting "Access Denied" errors
**A:** This usually means:
1. Your AWS credentials aren't configured
2. You don't have the right permissions
3. Bedrock isn't enabled in your region

**Fix:**
```bash
# Check your credentials
aws sts get-caller-identity

# Reconfigure if needed
aws configure
```

See the [Troubleshooting](#troubleshooting) section in README.md

### Q: Python isn't installed on my computer
**A:** 
1. Go to https://python.org/downloads/
2. Download Python 3.8 or higher
3. **Windows users:** Check "Add Python to PATH" during installation
4. Verify: `python --version`

### Q: What's a "virtual environment"?
**A:** It's a separate space for your project's tools. Think of it like a toolbox - you have one toolbox per project to keep things organized.

```bash
# Create one
python -m venv venv

# Activate it
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

---

## AWS & Bedrock Questions

### Q: What is AWS Bedrock?
**A:** AWS's service for using AI models like Claude. It's like Netflix for movies, but for AI models.

### Q: What is Claude?
**A:** An AI language model made by Anthropic, similar to ChatGPT but with a focus on safety.

### Q: Why Mumbai region (ap-south-1)?
**A:** This lab is configured for ap-south-1, but you can use any region where Bedrock is available. Just update the region in your code.

### Q: How do I enable Bedrock?
**A:** 
1. AWS Console → Bedrock → Model access
2. Click "Manage model access"
3. Enable "Claude 3.5 Sonnet v2"
4. Wait 2-3 minutes

### Q: Model access is "Pending" forever
**A:** 
- Wait 5-10 minutes (sometimes takes longer)
- Refresh the page
- Check you selected the right model
- Some accounts need approval from Anthropic (can take 24 hours)

---

## Guardrail Questions

### Q: What exactly is a guardrail?
**A:** Safety rules for AI. They check both what users send (input) and what AI responds (output) to prevent problems.

Think of it like:
- Highway guardrails = Keep cars from crashing
- AI guardrails = Keep AI from doing bad things

### Q: What's the difference between ANONYMIZE and BLOCK?
**A:** 
- **ANONYMIZE:** Replace sensitive data with placeholder (e.g., `[CREDIT_CARD]`)
  - Use when: You need to process the request
- **BLOCK:** Stop the entire message
  - Use when: The message itself is dangerous

### Q: Why can't my AI give investment advice?
**A:** 
1. Legal liability (bank could be sued if advice is bad)
2. Requires human expertise and licensing
3. AI doesn't know user's complete financial situation

### Q: Can I customize the denied topics?
**A:** Yes! In Lab 2, you can add any topics you want to block. Examples:
- Political discussions
- Medical diagnoses
- Legal advice
- Cryptocurrency trading

### Q: My guardrail isn't blocking things it should
**A:** Try:
1. Lower thresholds from HIGH → MEDIUM
2. Add more examples to denied topics
3. Test in AWS Console first
4. Check your PII types are selected

### Q: My guardrail is blocking too much
**A:** Try:
1. Raise thresholds from MEDIUM → HIGH
2. Be more specific in topic definitions
3. Add counter-examples (what should NOT block)

---

## Code Questions

### Q: "Module not found" error
**A:** 
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Install the module
pip install boto3 langchain-aws
```

### Q: Where do I put my Guardrail ID?
**A:** Replace `"your-guardrail-id-here"` in the code with your actual ID from AWS Console (found in Bedrock → Guardrails → Your guardrail)

### Q: The chatbot isn't responding
**A:** Check:
- ✅ Guardrail ID is correct
- ✅ Virtual environment activated
- ✅ AWS credentials configured
- ✅ Bedrock model access enabled
- ✅ Running from correct directory

### Q: I don't understand the Python code
**A:** That's okay! The lab explains each part. You can also:
- Read the comments (lines starting with #)
- Copy-paste and run it first
- Understand it later as you learn more

### Q: Can I use this in production?
**A:** The production example (Lab 7) is production-ready, but:
- ⚠️ Add your own authentication
- ⚠️ Set up proper logging
- ⚠️ Test extensively with your data
- ⚠️ Get legal/compliance review

---

## Cost & Billing Questions

### Q: What will I be charged for?
**A:** 
- Bedrock API calls (~$0.30)
- Guardrail checks (~$0.10)
- **Total:** ~$0.50

### Q: How do I avoid unexpected charges?
**A:** 
1. Set up billing alerts (we show you how)
2. Delete resources when done
3. Monitor AWS Cost Explorer
4. Use AWS Free Tier

### Q: Is there a free tier?
**A:** Yes! New AWS accounts get:
- 12 months of certain free services
- Always-free tier for some services
- This lab is designed to use free tier where possible

### Q: I got charged more than expected
**A:** 
1. Check AWS Cost Explorer
2. Look for running resources
3. Stop/delete anything you're not using
4. Contact AWS Support if needed

---

## Troubleshooting

### Q: Script runs but nothing happens
**A:** Check:
- You updated the Guardrail ID
- You're in the right directory
- Virtual environment is activated
- No error messages in terminal

### Q: "Command not found" error
**A:** 
- Try `python3` instead of `python`
- Try `pip3` instead of `pip`
- Make sure Python is installed
- On Windows, check PATH was added during install

### Q: Can't connect to AWS
**A:** 
```bash
# Test your connection
aws sts get-caller-identity

# If it fails, reconfigure
aws configure
```

### Q: Getting rate limit errors
**A:** You're making too many requests too quickly. Wait 1-2 minutes and try again.

---

## Learning Questions

### Q: I'm stuck and frustrated. Is this normal?
**A:** Yes! Everyone gets stuck. That's part of learning. Try:
1. Read the error message carefully
2. Check the Troubleshooting section
3. Take a 10-minute break
4. Ask for help (open a GitHub issue)

### Q: Do I need to understand everything?
**A:** No! It's okay to:
- Copy code and understand it later
- Skip advanced sections
- Come back to harder parts
- Focus on what interests you

### Q: What should I learn next?
**A:** After this lab:
- RAG (Retrieval Augmented Generation)
- LangChain agents
- More AWS services
- Full-stack AI applications

### Q: Can I add this to my resume?
**A:** Absolutely! You can say:
"Built secure AI banking assistant using AWS Bedrock, Python, and Claude AI. Implemented PII protection, topic filtering, and prompt injection prevention with comprehensive testing."

---

## Still Have Questions?

- 📝 Open an issue: [GitHub Issues](https://github.com/jagjitphull/bedrock-guardrails-lab/issues)
- 📚 Check AWS docs: [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
- 💬 Review existing issues: Someone might have already asked!

---

**Remember:** There are no stupid questions! Everyone starts somewhere. 🎓
