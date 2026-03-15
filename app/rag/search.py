import chromadb

client = chromadb.Client()
collection = client.get_or_create_collection("docs")

def search_docs(query):

    results = collection.query(
        query_texts=[query],
        n_results=2
    )

    return results["documents"]