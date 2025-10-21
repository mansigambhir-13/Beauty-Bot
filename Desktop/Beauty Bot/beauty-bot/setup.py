"""
Beauty Bot Setup Script
Initializes the beauty bot environment
"""

import os
import sys
import subprocess
from pathlib import Path

def create_virtual_environment():
    """Create virtual environment"""
    print("🐍 Creating virtual environment...")
    
    venv_name = "beauty_bot_env"
    
    if Path(venv_name).exists():
        print(f"⚠️  Virtual environment '{venv_name}' already exists")
        return venv_name
    
    try:
        subprocess.run([sys.executable, "-m", "venv", venv_name], check=True)
        print(f"✅ Created virtual environment: {venv_name}")
        return venv_name
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return None

def install_dependencies(venv_name):
    """Install dependencies in virtual environment"""
    print("📦 Installing dependencies...")
    
    if os.name == 'nt':  # Windows
        pip_path = Path(venv_name) / "Scripts" / "pip"
    else:  # Unix/Linux/macOS
        pip_path = Path(venv_name) / "bin" / "pip"
    
    try:
        subprocess.run([str(pip_path), "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_environment_file():
    """Setup .env file from template"""
    print("⚙️  Setting up environment file...")
    
    if Path(".env").exists():
        print("⚠️  .env file already exists")
        return True
    
    if not Path(".env.template").exists():
        print("❌ .env.template not found")
        return False
    
    try:
        # Copy template to .env
        with open(".env.template", "r") as template:
            content = template.read()
        
        with open(".env", "w") as env_file:
            env_file.write(content)
        
        print("✅ Created .env file from template")
        print("📝 Please edit .env file and add your OpenAI API key")
        return True
    except Exception as e:
        print(f"❌ Failed to setup .env file: {e}")
        return False

def main():
    """Main setup function"""
    print("🌸 Beauty Bot Setup Script 🌸")
    print("=" * 40)
    
    # Step 1: Create virtual environment
    venv_name = create_virtual_environment()
    if not venv_name:
        return False
    
    # Step 2: Install dependencies
    if not install_dependencies(venv_name):
        return False
    
    # Step 3: Setup environment file
    if not setup_environment_file():
        return False
    
    # Final instructions
    print("\n🎉 Beauty Bot setup completed!")
    print("\n📋 Next steps:")
    print("1. Edit .env file and add your OPENAI_API_KEY")
    
    if os.name == 'nt':  # Windows
        print(f"2. Activate virtual environment: {venv_name}\\Scripts\\activate")
    else:  # Unix/Linux/macOS
        print(f"2. Activate virtual environment: source {venv_name}/bin/activate")
    
    print("3. Test configuration: python beauty_bot_main.py --config-check")
    print("4. Run beauty bot: python beauty_bot_main.py --mode cli")
    print("\n✨ Enjoy your beauty consultations!")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
