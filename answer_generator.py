
import ollama

MODEL = "qwen3:4b-instruct"


def generate_answer(question, relevant_passages):
    """Generate an answer using passages from multiple documents."""

    if not relevant_passages:
        return {
            "answer": "I could not find this information in the provided documents.",
            "sources": []
        }

    context_parts = []

    for number, passage in enumerate(relevant_passages, start=1):
        context_parts.append(
            f"Passage {number}\n"
            f"Document: {passage['document']}\n"
            f"Page: {passage['page']}\n"
            f"Content: {passage['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are an AI document research assistant.

Answer using ONLY the supplied document passages.
Do not use outside knowledge or invent facts.

If the answer is not present, say:
"I could not find this information in the provided documents."

DOCUMENT PASSAGES:
{context}

QUESTION:
{question}

Give a clear and concise answer.
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 0}
    )

    answer = response["message"]["content"].strip()

    unsupported = (
        "I could not find this information in the provided documents."
    )

    if unsupported.lower() in answer.lower():
        sources = []
    else:
        sources = [
            {
                "document": passage["document"],
                "page": passage["page"],
                "score": passage["score"]
            }
            for passage in relevant_passages
        ]

    return {
        "answer": answer,
        "sources": sources
    }
