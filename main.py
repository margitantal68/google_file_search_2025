import time
import os
from google import genai
from google.genai import types

from dotenv import load_dotenv

load_dotenv()


GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

# --- Configuration ---
# Set your API key as an environment variable: export GEMINI_API_KEY="YOUR_API_KEY"
try:
    client = genai.Client()
except Exception as e:
    print(f"Error initializing client: {e}")
    print("Please ensure your GEMINI_API_KEY environment variable is set.")
    exit()

# File to use for the RAG system
# DOCUMENT_FILE_PATH = "data/hu-embeddings-infocommunications-2025-11.pdf"
DOCUMENT_FILE_PATH = "data/topics.txt"


# --- Step 1: Create a File Search Store ---
def create_file_search_store(client: genai.Client) -> types.FileSearchStore:
    print("1. Creating File Search Store...")
    try:
        # A persistent container for your documents and embeddings
        store = client.file_search_stores.create(
            config={'display_name': 'Simple RAG Demo Store'}
        )
        print(f"   Store created: {store.name}")
        return store
    except Exception as e:
        print(f"Error creating store: {e}")
        # Add cleanup logic or store lookup here for robustness in a real app
        raise

# --- Step 2: Upload and Import a Document ---
def upload_document_to_store(client: genai.Client, store_name: str, file_path: str):
    print(f"2. Uploading and importing document: {file_path}")
    try:
        # This function handles the file upload, chunking, and embedding/indexing
        operation = client.file_search_stores.upload_to_file_search_store(
            file_search_store_name=store_name,
            file=file_path,
            config={'display_name': os.path.basename(file_path)}
        )
        
        # Wait until the document is indexed
        print("   Indexing file (this may take a moment)...")
        while not operation.done:
            time.sleep(5)
            operation = client.operations.get(operation)
        
        print(f"   Indexing complete. File uploaded to store: {store_name}")
    except Exception as e:
        print(f"Error uploading file: {e}")
        raise

# --- Step 3: Query the RAG System ---
def query_rag_system(client: genai.Client, store_name: str, question: str):
    print(f"\n3. Querying the RAG system with question: '{question}'")
    
    # Configure the File Search tool to use the created store
    file_search_tool = types.Tool(
        file_search=types.FileSearch(
            file_search_store_names=[store_name]
        )
    )
    
    # Call generate_content, passing the tool config
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question,
        config=types.GenerateContentConfig(
            tools=[file_search_tool]
        )
    )
    
    print("\n" + "="*50)
    print("✨ Model Response (Grounded)")
    print("="*50)
    print(response.text)
    print("="*50)


def main():
    store = None
    try:
        store = create_file_search_store(client)
        store_name = store.name

        upload_document_to_store(client, store_name, DOCUMENT_FILE_PATH)

        print('Type "Exit" to quit.')
        while True:
            question = input("Enter your question: ").strip()
            if question.lower() == "wxit":
                print("Goodbye.")
                break
            if not question:
                print("Please enter a non-empty question.")
                continue
            query_rag_system(client, store_name, question)

    except Exception as err:
        print(f"\nAn error occurred during the main process: {err}")
    finally:
        if store:
            print(f"\nDeleting File Search Store: {store.name}")
            try:
                client.file_search_stores.delete(name=store.name, force=True)
                print("Cleanup successful.")
            except Exception as e:
                print(f"Error during cleanup (Store might still exist): {e}")

if __name__ == "__main__":
    main()


