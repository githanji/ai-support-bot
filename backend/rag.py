import chromadb

# Create local vector database
client = chromadb.Client()

collection = client.get_or_create_collection(name="faq_collection")


def add_data():

    # Prevent duplicate insert
    if collection.count() > 0:
        return

    with open("../data/faq.txt", "r", encoding="utf-8") as file:
        data = file.read()

    # Split by question blocks
    chunks = data.split("\n\n")

    for i, chunk in enumerate(chunks):
        collection.add(
            documents=[chunk],
            ids=[str(i)]
        )


def search_data(query):

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    documents = results["documents"][0]

    return " ".join(documents)