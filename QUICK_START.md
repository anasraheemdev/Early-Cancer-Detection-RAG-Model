# 🚀 Quick Start Guide

## Prerequisites
- Python 3.8+
- GROQ API key (get from [groq.com](https://groq.com))

## 1. Setup Environment

```bash
# Set your GROQ API key
# Windows:
set GROQ_API_KEY=your_api_key_here

# macOS/Linux:
export GROQ_API_KEY=your_api_key_here
```

## 2. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

## 3. Add Medical PDFs

Place your medical PDF files (cancer guides, WHO documents, etc.) in the `pdfs/` folder.

## 4. Run the Application

```bash
python app.py
```

## 5. Access the Chatbot

Open your browser and go to: **http://localhost:5000**

## 🧪 Test Your Setup

Run the test script to verify everything works:

```bash
python test_setup.py
```

## 📝 Example Questions

- "What are early symptoms of breast cancer?"
- "How often should I get cancer screening?"
- "What are risk factors for lung cancer?"
- "What are warning signs of skin cancer?"
- "How can I reduce my cancer risk?"

## ⚠️ Important Notes

- This is for **educational use only**
- Not a substitute for professional medical advice
- Always consult healthcare professionals
- Information is based on your provided PDFs

## 🆘 Troubleshooting

### Common Issues:

1. **GROQ API Key Error**
   - Make sure `GROQ_API_KEY` is set correctly
   - Get a key from [groq.com](https://groq.com)

2. **No PDFs Found**
   - Add PDF files to the `pdfs/` folder
   - Restart the application

3. **Import Errors**
   - Make sure you're in the virtual environment
   - Run `pip install -r requirements.txt`

4. **Slow First Run**
   - First run processes PDFs and creates embeddings
   - Subsequent runs will be faster

## 📁 File Structure

```
├── app.py              # Main application
├── requirements.txt    # Dependencies
├── setup.py           # Setup script
├── test_setup.py      # Test script
├── templates/
│   └── index.html     # Chat interface
├── pdfs/              # Medical PDFs
└── faiss_index/       # Vector store (auto-generated)
```

## 🎯 Next Steps

1. Add more medical PDFs to improve knowledge base
2. Customize the prompt in `app.py` for specific use cases
3. Adjust chunk size and overlap for better performance
4. Consider using GPU for faster embeddings

---

**Remember**: This chatbot provides educational information only. Always consult healthcare professionals for medical advice. 