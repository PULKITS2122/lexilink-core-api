from fastapi import FastAPI
import chromadb

# Initialize the FastAPI application app object
app = FastAPI(title="LexiLink Core API")

# --- ROOT ENDPOINT ---
@app.get("/")
def home():
    return {"status": "online", "message": "LexiLink Core API is running."}

# --- SEARCH ENDPOINT ---
@app.get("/search")
def search_documents(query: str):
    """
    Accepts a 'query' string parameter in the URL, searches the local 
    ChromaDB database, and returns the match as JSON data.
    """
    # 1. Connect to our local Chroma database folder
    db_client = chromadb.PersistentClient(path="./chroma_storage")
    
    try:
        collection = db_client.get_collection(name="munich_contracts")
        
        # 2. Run the query
        results = collection.query(
            query_texts=[query],
            n_results=1
        )
        
        # 3. Format and return the response safely
        if results and results['documents'] and len(results['documents'][0]) > 0:
            matched_text = results['documents'][0][0]
            return {
                "query": query,
                "status": "success",
                "match_found": True,
                "data": matched_text.strip()
            }
        else:
            return {"query": query, "match_found": False, "data": "No matching data found."}
            
    except Exception as e:
        return {"status": "error", "message": f"Could not access database: {str(e)}"}