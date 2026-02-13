#!/usr/bin/env python3
"""
Interactive Setup Wizard for Bedrock Guardrails Lab
Makes setup super easy for absolute beginners!
"""

import os
import sys
import subprocess
import json
from pathlib import Path

class Colors:
    """ANSI color codes for pretty terminal output"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_header(text):
    """Print a colorful header"""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text.center(70)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")

def print_success(text):
    """Print success message"""
    print(f"{Colors.OKGREEN}✅ {text}{Colors.ENDC}")

def print_info(text):
    """Print info message"""
    print(f"{Colors.OKCYAN}ℹ️  {text}{Colors.ENDC}")

def print_warning(text):
    """Print warning message"""
    print(f"{Colors.WARNING}⚠️  {text}{Colors.ENDC}")

def print_error(text):
    """Print error message"""
    print(f"{Colors.FAIL}❌ {text}{Colors.ENDC}")

def run_command(command, description):
    """Run a shell command with nice output"""
    print_info(f"{description}...")
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print_success(f"{description} - Done!")
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        print_error(f"{description} - Failed!")
        print(f"Error: {e.stderr}")
        return False, e.stderr

def check_python_version():
    """Ensure Python 3.8+"""
    print_header("Checking Python Version")
    
    version = sys.version_info
    print_info(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error("Python 3.8 or higher is required!")
        return False
    
    print_success("Python version is compatible!")
    return True

def check_aws_cli():
    """Check if AWS CLI is installed"""
    print_header("Checking AWS CLI")
    
    success, output = run_command("aws --version", "Checking AWS CLI installation")
    
    if not success:
        print_warning("AWS CLI not found!")
        print_info("Installation instructions:")
        print("  macOS/Linux: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html")
        print("  Windows: https://awscli.amazonaws.com/AWSCLIV2.msi")
        return False
    
    print_success("AWS CLI is installed!")
    return True

def configure_aws_credentials():
    """Help user configure AWS credentials"""
    print_header("AWS Credentials Configuration")
    
    # Check if credentials already exist
    success, output = run_command("aws sts get-caller-identity", "Checking existing AWS credentials")
    
    if success:
        print_success("AWS credentials are already configured!")
        print_info("Account information:")
        try:
            account_info = json.loads(output)
            print(f"  Account ID: {account_info.get('Account', 'Unknown')}")
            print(f"  User ARN: {account_info.get('Arn', 'Unknown')}")
        except:
            print(output)
        
        reconfigure = input("\nDo you want to reconfigure? (y/N): ").strip().lower()
        if reconfigure != 'y':
            return True
    
    print_info("Let's configure your AWS credentials!")
    print_info("You'll need:")
    print("  1. AWS Access Key ID")
    print("  2. AWS Secret Access Key")
    print("\nGet these from: AWS Console > IAM > Users > Security Credentials")
    print()
    
    access_key = input("AWS Access Key ID: ").strip()
    secret_key = input("AWS Secret Access Key: ").strip()
    region = input("Default region (default: ap-south-1): ").strip() or "ap-south-1"
    
    # Configure AWS CLI
    config_commands = [
        f"aws configure set aws_access_key_id {access_key}",
        f"aws configure set aws_secret_access_key {secret_key}",
        f"aws configure set region {region}",
        "aws configure set output json"
    ]
    
    for cmd in config_commands:
        subprocess.run(cmd, shell=True, check=True)
    
    # Verify
    success, output = run_command("aws sts get-caller-identity", "Verifying credentials")
    
    if success:
        print_success("AWS credentials configured successfully!")
        return True
    else:
        print_error("Failed to verify credentials. Please check your keys.")
        return False

def create_virtual_environment():
    """Create Python virtual environment"""
    print_header("Creating Virtual Environment")
    
    venv_path = Path("guardrails-lab-venv")
    
    if venv_path.exists():
        print_warning("Virtual environment already exists!")
        recreate = input("Do you want to recreate it? (y/N): ").strip().lower()
        if recreate == 'y':
            print_info("Removing existing virtual environment...")
            import shutil
            shutil.rmtree(venv_path)
        else:
            print_success("Using existing virtual environment!")
            return True
    
    success, _ = run_command(
        "python3 -m venv guardrails-lab-venv",
        "Creating virtual environment"
    )
    
    if success:
        print_success("Virtual environment created!")
        print_info("To activate it:")
        
        if sys.platform == "win32":
            print(f"  {Colors.BOLD}guardrails-lab-venv\\Scripts\\activate{Colors.ENDC}")
        else:
            print(f"  {Colors.BOLD}source guardrails-lab-venv/bin/activate{Colors.ENDC}")
        
        return True
    else:
        print_error("Failed to create virtual environment!")
        return False

def install_dependencies():
    """Install required Python packages"""
    print_header("Installing Python Dependencies")
    
    # Determine pip command
    if sys.platform == "win32":
        pip_cmd = "guardrails-lab-venv\\Scripts\\pip"
    else:
        pip_cmd = "guardrails-lab-venv/bin/pip"
    
    packages = [
        ("boto3==1.34.139", "AWS SDK for Python"),
        ("langchain==0.3.0", "LangChain framework"),
        ("langchain-aws==0.2.0", "LangChain AWS integration"),
        ("langchain-community==0.3.0", "LangChain community tools")
    ]
    
    for package, description in packages:
        print_info(f"Installing {description}...")
        success, _ = run_command(
            f"{pip_cmd} install {package}",
            f"Installing {package}"
        )
        
        if not success:
            print_error(f"Failed to install {package}")
            return False
    
    print_success("All dependencies installed successfully!")
    return True

def check_bedrock_access():
    """Check if user has Bedrock model access"""
    print_header("Checking Bedrock Model Access")
    
    print_info("Checking Claude 3.5 Sonnet v2 access...")
    
    # Try to list models
    success, output = run_command(
        'aws bedrock list-foundation-models --region ap-south-1 --query "modelSummaries[?contains(modelId, \'claude-3-5-sonnet\')].modelId"',
        "Querying available models"
    )
    
    if success:
        print_success("Bedrock access confirmed!")
        print_info("Available Claude models:")
        print(output)
    else:
        print_warning("Unable to verify Bedrock access")
        print_info("You may need to:")
        print("  1. Enable Bedrock in your AWS account")
        print("  2. Request model access in Bedrock Console")
        print("  3. Complete Anthropic's use case form")
    
    return True

def create_config_file():
    """Create a configuration file template"""
    print_header("Creating Configuration File")
    
    config = {
        "aws_region": "ap-south-1",
        "bedrock_model": "anthropic.claude-3-5-sonnet-20241022-v2:0",
        "guardrail_id": "REPLACE_WITH_YOUR_GUARDRAIL_ID",
        "guardrail_version": "DRAFT",
        "max_tokens": 2000,
        "temperature": 0.7
    }
    
    config_path = Path("guardrail_config.json")
    
    if config_path.exists():
        print_warning("Configuration file already exists!")
        overwrite = input("Overwrite it? (y/N): ").strip().lower()
        if overwrite != 'y':
            print_info("Keeping existing configuration file")
            return True
    
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)
    
    print_success("Configuration file created: guardrail_config.json")
    print_info("Remember to update 'guardrail_id' after creating your guardrail!")
    
    return True

def display_next_steps():
    """Show next steps to the user"""
    print_header("Setup Complete! 🎉")
    
    print(f"{Colors.OKGREEN}Congratulations! Your environment is ready.{Colors.ENDC}\n")
    
    print(f"{Colors.BOLD}Next Steps:{Colors.ENDC}\n")
    
    steps = [
        ("1. Activate virtual environment", 
         "source guardrails-lab-venv/bin/activate" if sys.platform != "win32" else "guardrails-lab-venv\\Scripts\\activate"),
        ("2. Open the lab guide", 
         "Open bedrock-guardrails-banking-lab.md in your favorite editor"),
        ("3. Create your guardrail", 
         "Follow Part 3 in the lab guide"),
        ("4. Update config file", 
         "Edit guardrail_config.json with your guardrail ID"),
        ("5. Run tests", 
         "python test_guardrail.py")
    ]
    
    for step, command in steps:
        print(f"{Colors.OKCYAN}{step}:{Colors.ENDC}")
        print(f"  {Colors.BOLD}{command}{Colors.ENDC}\n")
    
    print(f"\n{Colors.WARNING}💡 Pro Tips:{Colors.ENDC}")
    print("  • Keep your AWS credentials secure")
    print("  • Start with the Console-based exercises before coding")
    print("  • Test thoroughly before production use")
    print("  • Check AWS CloudWatch for detailed logs\n")

def main():
    """Main setup wizard"""
    print(f"""
{Colors.HEADER}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║           AWS Bedrock Guardrails Lab - Setup Wizard              ║
║                                                                   ║
║               Banking AI Security & Compliance                    ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Colors.ENDC}
""")
    
    print(f"{Colors.OKCYAN}This wizard will help you set up your development environment.{Colors.ENDC}")
    print(f"{Colors.OKCYAN}Each step will be checked and configured automatically.{Colors.ENDC}\n")
    
    input("Press Enter to begin...")
    
    # Run all setup steps
    steps = [
        ("Python Version Check", check_python_version),
        ("AWS CLI Check", check_aws_cli),
        ("AWS Credentials", configure_aws_credentials),
        ("Virtual Environment", create_virtual_environment),
        ("Python Dependencies", install_dependencies),
        ("Bedrock Access", check_bedrock_access),
        ("Configuration File", create_config_file)
    ]
    
    failed_steps = []
    
    for step_name, step_func in steps:
        try:
            success = step_func()
            if not success:
                failed_steps.append(step_name)
        except KeyboardInterrupt:
            print(f"\n\n{Colors.WARNING}Setup interrupted by user{Colors.ENDC}")
            sys.exit(1)
        except Exception as e:
            print_error(f"Unexpected error in {step_name}: {str(e)}")
            failed_steps.append(step_name)
    
    # Summary
    print(f"\n{Colors.HEADER}{'='*70}{Colors.ENDC}")
    
    if failed_steps:
        print_warning(f"Setup completed with {len(failed_steps)} warning(s):")
        for step in failed_steps:
            print(f"  • {step}")
        print(f"\n{Colors.WARNING}You may need to fix these issues manually.{Colors.ENDC}")
    else:
        display_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Setup cancelled{Colors.ENDC}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Fatal error: {str(e)}")
        sys.exit(1)
