
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def split_into_chunks(text, chunk_size=80):
    """Split text into passages while preserving page labels."""

    chunks = []

    sections = text.split("[Page ")

    for section in sections:
        if not section.strip():
            continue

        if "]" in section:
            page_number, content = section.split("]", 1)
            page = page_number.strip()
        else:
            content = section
            page = "Unknown"

        words = content.split()

        for start in range(0, len(words), chunk_size):
            passage = " ".join(words[start:start + chunk_size])

            if passage.strip():
                chunks.append({
                    "page": page,
                    "text": passage
                })

    return chunks


def retrieve_relevant_chunks(question, documents, top_k=3):
    """Retrieve relevant passages from multiple documents."""

    all_chunks = []

    for document_name, document_text in documents.items():
        chunks = split_into_chunks(document_text)

        for chunk in chunks:
            chunk["document"] = document_name
            all_chunks.append(chunk)

    if not all_chunks:
        return []

    texts = [chunk["text"] for chunk in all_chunks]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        vectors = vectorizer.fit_transform(texts)
        question_vector = vectorizer.transform([question])
    except ValueError:
        return []

    scores = cosine_similarity(
        question_vector,
        vectors
    ).flatten()

    ranked = scores.argsort()[::-1]

    results = []

    for index in ranked:
        if scores[index] <= 0:
            continue

        chunk = all_chunks[index]

        results.append({
            "document": chunk["document"],
            "page": chunk["page"],
            "text": chunk["text"],
            "score": float(scores[index])
        })

        if len(results) >= top_k:
            break

    return results
