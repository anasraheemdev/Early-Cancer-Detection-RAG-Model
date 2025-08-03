#!/usr/bin/env python3
"""
Setup script for Early Cancer Diagnosis RAG Chatbot
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_groq_api_key():
    """Check if GROQ API key is set"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ GROQ_API_KEY environment variable is not set!")
        print("Please set it using:")
        print("  Windows: set GROQ_API_KEY=your_api_key_here")
        print("  macOS/Linux: export GROQ_API_KEY=your_api_key_here")
        return False
    print("✅ GROQ API key is configured")
    return True

def check_pdfs_folder():
    """Check if PDFs folder exists and contains files"""
    pdfs_folder = Path("pdfs")
    if not pdfs_folder.exists():
        print("❌ 'pdfs' folder not found!")
        print("Creating 'pdfs' folder...")
        pdfs_folder.mkdir(exist_ok=True)
        print("✅ Created 'pdfs' folder")
        print("Please add your medical PDF files to the 'pdfs' folder")
        return False
    
    pdf_files = list(pdfs_folder.glob("*.pdf"))
    if not pdf_files:
        print("❌ No PDF files found in 'pdfs' folder!")
        print("Please add medical PDF files to the 'pdfs' folder")
        return False
    
    print(f"✅ Found {len(pdf_files)} PDF file(s) in 'pdfs' folder:")
    for pdf_file in pdf_files:
        print(f"  - {pdf_file.name}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_templates_folder():
    """Create templates folder if it doesn't exist"""
    templates_folder = Path("templates")
    if not templates_folder.exists():
        print("❌ 'templates' folder not found!")
        print("Creating 'templates' folder...")
        templates_folder.mkdir(exist_ok=True)
        print("✅ Created 'templates' folder")
        return False
    print("✅ Templates folder exists")
    return True

def main():
    """Main setup function"""
    print("🏥 Early Cancer Diagnosis RAG Chatbot Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check GROQ API key
    if not check_groq_api_key():
        print("\n💡 To get a GROQ API key:")
        print("1. Visit https://groq.com")
        print("2. Sign up for an account")
        print("3. Get your API key from the dashboard")
        print("4. Set it as an environment variable")
        sys.exit(1)
    
    # Check/create folders
    create_templates_folder()
    check_pdfs_folder()
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Add medical PDF files to the 'pdfs' folder")
    print("2. Run: python app.py")
    print("3. Open http://localhost:5000 in your browser")
    print("\n⚠️  Remember: This is for educational use only!")
    print("   Always consult healthcare professionals for medical advice.")

if __name__ == "__main__":
    main() 