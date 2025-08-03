# Early Cancer Diagnosis RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Flask that provides educational information about early cancer diagnosis using medical PDFs and AI.

## Features

- 🤖 **AI-Powered Responses**: Uses GROQ-compatible LLM (Llama 3) for accurate medical information
- 📚 **PDF Processing**: Automatically processes medical PDFs from a local folder
- 🔍 **Vector Search**: FAISS-based semantic search for relevant information retrieval
- 💬 **Modern Chat Interface**: Beautiful, responsive web UI with real-time chat
- ⚠️ **Medical Disclaimer**: Clear educational use disclaimer for safety
- 📱 **Mobile Responsive**: Works on desktop and mobile devices

## Architecture

- **Frontend**: Flask + HTML/CSS/JavaScript
- **Backend**: Flask with LangChain for RAG pipeline
- **Vector Store**: FAISS for efficient similarity search
- **Embeddings**: HuggingFace Sentence Transformers
- **LLM**: GROQ API with Llama 3 model
- **Document Processing**: LangChain PDF loaders and text splitters

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- GROQ API key (get from [groq.com](https://groq.com))

### 2. Installation

```bash
# Clone or download the project files
# Navigate to the project directory

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Setup

Set your GROQ API key as an environment variable:

```bash
# On Windows:
set GROQ_API_KEY=your_groq_api_key_here

# On macOS/Linux:
export GROQ_API_KEY=your_groq_api_key_here
```

### 4. Add Medical PDFs

1. Create a `pdfs` folder in the project directory
2. Add your medical PDF files (cancer guides, WHO documents, etc.) to the `pdfs` folder
3. The system will automatically process these PDFs on first run

### 5. Run the Application

```bash
python app.py
```

The application will:
- Process all PDFs in the `pdfs` folder
- Create FAISS vector embeddings
- Start the Flask server on `http://localhost:5000`

## Usage

1. Open your browser and go to `http://localhost:5000`
2. You'll see the chat interface with the medical disclaimer
3. Ask questions about:
   - Early cancer symptoms
   - Risk factors
   - Screening guidelines
   - Prevention methods
   - Types of cancer

## Example Questions

- "What are the early symptoms of breast cancer?"
- "What are the risk factors for lung cancer?"
- "How often should I get cancer screening?"
- "What are the warning signs of skin cancer?"
- "How can I reduce my cancer risk?"

## Important Notes

⚠️ **Medical Disclaimer**: This chatbot is for educational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns.

## File Structure

```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Chat interface template
├── pdfs/                 # Medical PDF files (create this folder)
└── faiss_index/          # FAISS vector store (auto-generated)
```

## Configuration

You can modify these settings in `app.py`:

- `PDF_FOLDER`: Folder containing medical PDFs
- `EMBEDDING_MODEL`: HuggingFace embedding model
- `GROQ_MODEL`: GROQ LLM model name
- `TEMPERATURE`: LLM response randomness (0.2 for accuracy)
- `CHUNK_SIZE`: Text chunk size for processing
- `CHUNK_OVERLAP`: Overlap between text chunks

## Troubleshooting

### Common Issues

1. **GROQ API Key Error**: Make sure your GROQ_API_KEY environment variable is set correctly
2. **No PDFs Found**: Ensure you have PDF files in the `pdfs` folder
3. **Memory Issues**: Reduce `CHUNK_SIZE` if processing large PDFs
4. **Slow Processing**: First run will be slower as it creates embeddings

### Performance Tips

- Use smaller PDF files for faster processing
- The FAISS index is saved locally, so subsequent runs will be faster
- Consider using GPU for embeddings if available

## Security & Privacy

- All processing happens locally (except LLM API calls)
- No user data is stored permanently
- Medical information is sourced from your provided PDFs
- Always verify information with healthcare professionals

## Contributing

This is an educational project. For medical applications, ensure compliance with healthcare regulations and consult medical professionals.

## License

This project is for educational purposes. Please ensure compliance with medical information regulations in your jurisdiction. 