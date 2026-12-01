
from pathlib import Path

from document_reader import read_document
from retriever import retrieve_relevant_chunks
from answer_generator import generate_answer


def load_documents(folder="documents"):
    """Load every supported PDF and TXT document."""

    documents = {}

    folder_path = Path(folder)

    for file_path in folder_path.iterdir():

        if file_path.suffix.lower() not in [".pdf", ".txt"]:
            continue

        try:
            content = read_document(file_path)
            documents[file_path.name] = content

            print(f"Loaded: {file_path.name}")

        except Exception as error:
            print(f"Could not load {file_path.name}: {error}")

    return documents


def main():
    print("=" * 55)
    print("MULTI-DOCUMENT AI RESEARCH AGENT")
    print("=" * 55)

    documents = load_documents()

    if not documents:
        print("No readable PDF or TXT documents found.")
        return

    print(f"\nSuccessfully loaded {len(documents)} document(s).")

    print("\nYou can now ask questions about your documents.")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYour question: ").strip()

        if question.lower() == "exit":
            print("Research session ended.")
            break

        if not question:
            print("Please enter a question.")
            continue

        passages = retrieve_relevant_chunks(
            question,
            documents,
            top_k=3
        )

        print("\nGenerating answer...")

        result = generate_answer(question, passages)

        print("\nANSWER")
        print("-" * 55)
        print(result["answer"])

        print("\nSOURCES")
        print("-" * 55)

        if result["sources"]:
            for source in result["sources"]:
                print(f"Document: {source['document']}")
                print(f"Page: {source['page']}")
                print(f"Relevance score: {source['score']:.4f}")
        else:
            print("No supporting passages found.")


if __name__ == "__main__":
    main()
