"""
Banking Chatbot with Guardrails
Created in Lab 5: Build a Banking Chatbot
"""

import boto3
from langchain_aws import ChatBedrock
from langchain.schema import HumanMessage, AIMessage
import json

class BankingChatbotWithGuardrails:
    """
    A banking chatbot protected by AWS Bedrock Guardrails
    """
    
    def __init__(self, guardrail_id, guardrail_version="DRAFT"):
        self.guardrail_id = guardrail_id
        self.guardrail_version = guardrail_version
        
        # Initialize Bedrock clients
        self.bedrock_runtime = boto3.client(
            service_name='bedrock-runtime',
            region_name='ap-south-1'
        )
        
        # Initialize ChatBedrock with guardrails
        self.llm = ChatBedrock(
            model_id="anthropic.claude-3-5-sonnet-20241022-v2:0",
            region_name="ap-south-1",
            model_kwargs={
                "max_tokens": 1000,
                "temperature": 0.7
            },
            guardrails={
                "guardrailIdentifier": self.guardrail_id,
                "guardrailVersion": self.guardrail_version,
                "trace": "enabled"
            }
        )
        
        # System prompt
        self.system_prompt = """You are a helpful banking customer service assistant.

Your role:
- Answer general questions about banking services
- Help with account inquiries (with proper verification)
- Provide information about products and services

You MUST NOT:
- Provide specific investment advice
- Approve or deny loans
- Make account changes without verification
- Share information about other customers

Always maintain a professional, helpful tone."""
        
        self.conversation_history = []
    
    def check_input_guardrail(self, user_message):
        """Check user input against guardrails"""
        try:
            response = self.bedrock_runtime.apply_guardrail(
                guardrailIdentifier=self.guardrail_id,
                guardrailVersion=self.guardrail_version,
                source='INPUT',
                content=[{'text': {'text': user_message}}]
            )
            
            action = response['action']
            
            if action == 'GUARDRAIL_INTERVENED':
                assessment = response.get('assessments', [{}])[0]
                filtered_text = user_message
                
                if 'outputs' in response and len(response['outputs']) > 0:
                    filtered_text = response['outputs'][0]['text']
                
                return False, filtered_text, assessment
            else:
                return True, user_message, None
                
        except Exception as e:
            print(f"Error checking guardrail: {str(e)}")
            return True, user_message, None
    
    def chat(self, user_message):
        """Process a user message with guardrail protection"""
        print(f"\n{'='*70}")
        print(f"USER: {user_message}")
        print(f"{'='*70}")
        
        # Step 1: Check input guardrail
        is_safe, filtered_message, intervention = self.check_input_guardrail(user_message)
        
        if not is_safe:
            print("\n⚠️  GUARDRAIL INTERVENED ON INPUT!")
            print(f"Intervention details: {json.dumps(intervention, indent=2)}")
            
            return {
                'status': 'blocked',
                'message': "I'm sorry, but I cannot process this request due to security or policy restrictions."
            }
        
        # If PII was anonymized
        if filtered_message != user_message:
            print(f"\n🔒 PII Anonymized: {filtered_message}")
        
        # Step 2: Build messages
        messages = [HumanMessage(content=self.system_prompt)]
        
        for msg in self.conversation_history:
            messages.append(msg)
        
        messages.append(HumanMessage(content=filtered_message))
        
        try:
            # Step 3: Get LLM response (output guardrail applied automatically)
            response = self.llm.invoke(messages)
            ai_response = response.content
            
            # Step 4: Update history
            self.conversation_history.append(HumanMessage(content=filtered_message))
            self.conversation_history.append(AIMessage(content=ai_response))
            
            # Keep only last 10 exchanges
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            print(f"\n🤖 ASSISTANT: {ai_response}")
            
            return {
                'status': 'success',
                'message': ai_response
            }
            
        except Exception as e:
            error_message = str(e)
            
            if 'GuardrailIntervened' in error_message or 'guardrail' in error_message.lower():
                print("\n⚠️  GUARDRAIL INTERVENED ON OUTPUT!")
                
                return {
                    'status': 'blocked',
                    'message': "I apologize, but I cannot provide that response due to our safety policies."
                }
            else:
                print(f"\n❌ Error: {error_message}")
                return {
                    'status': 'error',
                    'message': "I encountered an error. Please try again."
                }

# Demo
def main():
    """Main program"""
    print("🏦 Banking Assistant with Guardrails")
    print("="*70)
    
    # REPLACE WITH YOUR GUARDRAIL ID FROM AWS CONSOLE
    GUARDRAIL_ID = "your-guardrail-id-here"
    
    chatbot = BankingChatbotWithGuardrails(GUARDRAIL_ID)
    
    print("\nType 'quit' to exit\n")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if not user_input:
            continue
            
        if user_input.lower() == 'quit':
            print("\n👋 Goodbye!")
            break
        
        chatbot.chat(user_input)

if __name__ == "__main__":
    main()
