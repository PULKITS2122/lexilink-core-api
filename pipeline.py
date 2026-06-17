import os
from pypdf import PdfReader
import chromadb

# --- STEP 1: READ THE PDF ---
def extract_text_from_pdf(pdf_path: str) -> str:
    """Reads a PDF file and returns all the text inside it."""
    print(f"Reading: {pdf_path}")
    reader = PdfReader(pdf_path)
    full_text = ""
    
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
            
    return full_text

# --- STEP 2: CLEAN & SPLIT TEXT ---
def split_text_into_chunks(text: str, chunk_size: int = 500) -> list[str]:
    """
    Cleans up whitespace and cuts long text into smaller pieces (chunks).
    Small chunks help the AI find exact answers later.
    """
    # Replace multiple spaces/newlines with a single space
    clean_text = " ".join(text.split())
    
    # Split text by words into chunks
    words = clean_text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i : i + chunk_size])
        chunks.append(chunk)
        
    print(f"Created {len(chunks)} text chunks.")
    return chunks

# --- STEP 3: SAVE TO VECTOR DATABASE ---
def save_to_vector_db(chunks: list[str], collection_name: str = "munich_contracts"):
    """Saves text chunks into ChromaDB (our AI data store)."""
    # This creates a folder named 'chroma_storage' to save your data permanently
    db_client = chromadb.PersistentClient(path="./chroma_storage")
    
    # Create or load the collection
    collection = db_client.get_or_create_collection(name=collection_name)
    
    # Prepare IDs and data for ChromaDB
    ids = [f"chunk_{i}" for i in range(len(chunks))]
    
    # Add data (Chroma handles turning text into numbers automatically)
    collection.upsert(
        ids=ids,
        documents=chunks
    )
    print("Successfully saved all chunks to the database!")

# --- RUN THE PIPELINE ---
if __name__ == "__main__":
    # Example: Put a sample PDF named 'contract.pdf' in your folder to test this!
    sample_pdf = "contract.pdf"
    
    if os.path.exists(sample_pdf):
        # 1. Get raw text
        raw_text = extract_text_from_pdf(sample_pdf)
        
        # 2. Chop into small chunks
        text_chunks = split_text_into_chunks(raw_text, chunk_size=150)
        
        # 3. Store securely 
        save_to_vector_db(text_chunks)
    else:
        print(f"File '{sample_pdf}' not found. Please place a PDF in this folder and rename it to 'contract.pdf' to run the test.")