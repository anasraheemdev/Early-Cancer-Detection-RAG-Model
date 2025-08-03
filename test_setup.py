#!/usr/bin/env python3
"""
Test script for Early Cancer Diagnosis RAG Chatbot
"""

import os
import sys
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import flask
        print("✅ Flask imported successfully")
    except ImportError as e:
        print(f"❌ Flask import failed: {e}")
        return False
    
    try:
        import langchain
        print("✅ LangChain imported successfully")
    except ImportError as e:
        print(f"❌ LangChain import failed: {e}")
        return False
    
    try:
        import faiss
        print("✅ FAISS imported successfully")
    except ImportError as e:
        print(f"❌ FAISS import failed: {e}")
        return False
    
    try:
        from sentence_transformers import SentenceTransformer
        print("✅ SentenceTransformers imported successfully")
    except ImportError as e:
        print(f"❌ SentenceTransformers import failed: {e}")
        return False
    
    try:
        import groq
        print("✅ GROQ imported successfully")
    except ImportError as e:
        print(f"❌ GROQ import failed: {e}")
        return False
    
    return True

def test_files():
    """Test if all required files exist"""
    print("\n📁 Testing file structure...")
    
    required_files = [
        "app.py",
        "requirements.txt",
        "README.md",
        "templates/index.html"
    ]
    
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✅ {file_path} exists")
        else:
            print(f"❌ {file_path} missing")
            return False
    
    return True

def test_pdfs():
    """Test if PDF files are available"""
    print("\n📄 Testing PDF files...")
    
    pdfs_folder = Path("pdfs")
    if not pdfs_folder.exists():
        print("❌ 'pdfs' folder not found")
        return False
    
    pdf_files = list(pdfs_folder.glob("*.pdf"))
    if not pdf_files:
        print("❌ No PDF files found in 'pdfs' folder")
        return False
    
    print(f"✅ Found {len(pdf_files)} PDF file(s):")
    for pdf_file in pdf_files:
        print(f"  - {pdf_file.name} ({pdf_file.stat().st_size / 1024 / 1024:.1f} MB)")
    
    return True

def test_environment():
    """Test environment variables"""
    print("\n🔑 Testing environment...")
    
    groq_key = os.getenv("GROQ_API_KEY")
    if groq_key:
        print("✅ GROQ_API_KEY is set")
        return True
    else:
        print("❌ GROQ_API_KEY is not set")
        print("Please set it using:")
        print("  Windows: set GROQ_API_KEY=your_api_key_here")
        print("  macOS/Linux: export GROQ_API_KEY=your_api_key_here")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Early Cancer Diagnosis RAG Chatbot Setup")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_files,
        test_pdfs,
        test_environment
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready to run.")
        print("\n🚀 To start the application:")
        print("   python app.py")
        print("\n🌐 Then open http://localhost:5000 in your browser")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main() 