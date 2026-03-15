import chromadb

client = chromadb.Client()
collection = client.get_or_create_collection("docs")

docs = [
"Returns are allowed within 30 days.",
"Shipping takes 3 to 5 business days.",
"Customers can cancel orders before shipment."
]

collection.add(
documents=docs,
ids=[str(i) for i in range(len(docs))]
)

print("Documents loaded.")