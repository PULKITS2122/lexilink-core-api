import chromadb

def run_local_search_agent(user_query: str):
    print(f"Agent received task: '{user_query}'\n")
    
    # 1. Connect to our local Chroma database
    db_client = chromadb.PersistentClient(path="./chroma_storage")
    collection = db_client.get_collection(name="munich_contracts")
    
    # 2. Find the relevant text chunk
    print("Searching local database...")
    results = collection.query(
        query_texts=[user_query],
        n_results=1
    )
    
    # 3. Print the answer directly from your data
    if results and results['documents'] and len(results['documents'][0]) > 0:
        context_text = results['documents'][0][0]
        
        print("\n--- [LOCAL AI AGENT RESPONSE] ---")
        print("Based on your local PDF documents, here is the exact match found:")
        print(f">> {context_text.strip()}")
        print("---------------------------------")
    else:
        print("Agent Error: No matches found in the database.")

if __name__ == "__main__":
    # Change this word to match something written inside your PDF file
    user_request = "Distanzlernen" 
    
    run_local_search_agent(user_request)