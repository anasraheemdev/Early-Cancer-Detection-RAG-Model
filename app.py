import os
import logging
from typing import List, Dict, Any
from pathlib import Path
from dotenv import load_dotenv

from flask import Flask, render_template, request, jsonify
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configuration
PDF_FOLDER = "pdfs"
FAISS_INDEX_PATH = "faiss_index"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GROQ_MODEL = "llama3-8b-8192"  # Using Llama 3 via Groq
TEMPERATURE = 0.2
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Ensure PDF folder exists
os.makedirs(PDF_FOLDER, exist_ok=True)

class CancerRAGBot:
    def __init__(self):
        self.embeddings = None
        self.vectorstore = None
        self.qa_chain = None
        self.llm = None
        
    def initialize_components(self):
        """Initialize all RAG components"""
        logger.info("Initializing RAG components...")
        
        # Initialize embeddings
        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL,
            model_kwargs={'device': 'cpu'}
        )
        
        # Initialize LLM
        self.llm = ChatGroq(
            model_name=GROQ_MODEL,
            temperature=TEMPERATURE,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
        
        # Load or create vector store
        self.load_or_create_vectorstore()
        
        # Create QA chain
        self.create_qa_chain()
        
        logger.info("RAG components initialized successfully!")
    
    def load_pdfs(self) -> List[str]:
        """Load all PDFs from the PDF folder"""
        pdf_files = []
        pdf_folder = Path(PDF_FOLDER)
        
        if pdf_folder.exists():
            for pdf_file in pdf_folder.glob("*.pdf"):
                pdf_files.append(str(pdf_file))
                logger.info(f"Found PDF: {pdf_file}")
        
        return pdf_files
    
    def process_pdfs(self) -> List[str]:
        """Process PDFs and return text chunks"""
        pdf_files = self.load_pdfs()
        all_chunks = []
        
        if not pdf_files:
            logger.warning("No PDF files found in the pdfs folder!")
            return all_chunks
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
        )
        
        for pdf_file in pdf_files:
            try:
                loader = PyPDFLoader(pdf_file)
                pages = loader.load()
                chunks = text_splitter.split_documents(pages)
                all_chunks.extend(chunks)
                logger.info(f"Processed {pdf_file}: {len(chunks)} chunks")
            except Exception as e:
                logger.error(f"Error processing {pdf_file}: {e}")
        
        return all_chunks
    
    def load_or_create_vectorstore(self):
        """Load existing FAISS index or create new one"""
        if os.path.exists(FAISS_INDEX_PATH) and os.path.exists(f"{FAISS_INDEX_PATH}/index.faiss"):
            logger.info("Loading existing FAISS index...")
            self.vectorstore = FAISS.load_local(FAISS_INDEX_PATH, self.embeddings, allow_dangerous_deserialization=True)
            logger.info("FAISS index loaded successfully!")
        else:
            logger.info("Creating new FAISS index...")
            chunks = self.process_pdfs()
            
            if not chunks:
                logger.error("No documents to process!")
                return
            
            self.vectorstore = FAISS.from_documents(chunks, self.embeddings)
            self.vectorstore.save_local(FAISS_INDEX_PATH)
            logger.info(f"FAISS index created and saved with {len(chunks)} chunks!")
    
    def create_qa_chain(self):
        """Create the QA chain with custom prompt"""
        # Custom prompt for medical guidance
        prompt_template = """You are a helpful medical information assistant specializing in early cancer diagnosis guidance. 
        You provide educational information based on reliable medical sources.

        IMPORTANT: Always remind users that this information is for educational purposes only and they should consult healthcare professionals for medical advice.

        Context: {context}

        Question: {question}

        Answer the question based on the provided context. Be accurate, clear, and compassionate. 
        If the information is not available in the context, say so clearly.
        Always end with a reminder about consulting healthcare professionals.

        Answer:"""

        PROMPT = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        # Create retrieval QA chain
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(
                search_type="similarity",
                search_kwargs={"k": 5}
            ),
            chain_type_kwargs={"prompt": PROMPT},
            return_source_documents=True
        )
    
    def get_answer(self, question: str) -> Dict[str, Any]:
        """Get answer for a given question"""
        try:
            # Add medical context to the question
            enhanced_question = f"Early cancer diagnosis guidance: {question}"
            
            result = self.qa_chain({"query": enhanced_question})
            
            answer = result["result"]
            source_docs = result.get("source_documents", [])
            
            # Extract source information
            sources = []
            for doc in source_docs:
                if hasattr(doc, 'metadata') and 'source' in doc.metadata:
                    source = doc.metadata['source']
                    # Clean up source path for display
                    source_name = os.path.basename(source)
                    sources.append(source_name)
            
            return {
                "answer": answer,
                "sources": list(set(sources)),  # Remove duplicates
                "success": True
            }
            
        except Exception as e:
            logger.error(f"Error generating answer: {e}")
            return {
                "answer": "I apologize, but I encountered an error while processing your question. Please try again or consult a healthcare professional for medical advice.",
                "sources": [],
                "success": False
            }

# Initialize the RAG bot
rag_bot = CancerRAGBot()

@app.route('/')
def index():
    """Render the main chat interface"""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    """Handle chat questions"""
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({
                "answer": "Please provide a question about early cancer diagnosis.",
                "sources": [],
                "success": False
            })
        
        # Get answer from RAG bot
        result = rag_bot.get_answer(question)
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error in /ask endpoint: {e}")
        return jsonify({
            "answer": "I apologize, but I encountered an error. Please try again or consult a healthcare professional.",
            "sources": [],
            "success": False
        })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "Cancer RAG Bot is running"})

def main():
    """Initialize and run the Flask app"""
    try:
        # Initialize RAG components
        rag_bot.initialize_components()
        
        # Run the Flask app
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except Exception as e:
        logger.error(f"Failed to start application: {e}")
        raise

if __name__ == '__main__':
    main() 