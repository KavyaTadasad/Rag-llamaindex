from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
import os



def load_documents():
    return SimpleDirectoryReader("data").load_data()
 

def get_models():
    llm = Ollama(model="llama3")
    return llm

# Step 3: Create or Load Index
def get_index(documents):
    if os.path.exists("storage"):
        storage_context = StorageContext.from_defaults(persist_dir="storage")
        index = load_index_from_storage(storage_context)
    else:
        index = VectorStoreIndex.from_documents(documents)
        index.storage_context.persist(persist_dir="storage")
    return index

# Step 4: Query Engine
def get_query_engine(index, llm):
    return index.as_query_engine(
        llm=llm,
        similarity_top_k=3
    )

# Step 5: Main CLI App
def main():
    print("📚 LlamaIndex RAG Chatbot (CLI)")
    print("Type 'exit' to quit\n")

    # ✅ Use Ollama for embeddings (NO API needed)
    Settings.embed_model = OllamaEmbedding(
        model_name="nomic-embed-text"
    )

    documents = load_documents()
    llm = get_models()
    index = get_index(documents)
    query_engine = get_query_engine(index, llm)

    while True:
        query = input("👉 Ask a question: ")

        if query.lower() == "exit":
            break

        response = query_engine.query(query)
        print("\n🤖 Answer:", response, "\n")


if __name__ == "__main__":
    main()
