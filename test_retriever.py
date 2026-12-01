
from document_reader import read_document
from retriever import retrieve_relevant_chunks

document = read_document("documents/sample.pdf")

question = "What is Retrieval-Augmented Generation?"

results = retrieve_relevant_chunks(
    question,
    document,
    top_k=3
)

print("QUESTION:", question)
print("\nRELEVANT PASSAGES")
print("=" * 50)

if results:
    for number, passage in enumerate(results, start=1):
        print(f"\nPassage {number}:")
        print("Source page:", passage["page"])
        print("Relevance score:", round(passage["score"], 4))
        print("Text:", passage["text"])
else:
    print("No relevant passages found.")
