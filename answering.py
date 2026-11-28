from app.services.retrieval import search_chunks

def grounded_answer(db, question: str):
    hits = search_chunks(db, question, 8)
    sources = [{"document_id": doc.id, "title": doc.title, "citation": chunk.citation_label,
                "excerpt": chunk.content[:900], "source_url": doc.source_url}
               for _, chunk, doc in hits]
    if not sources:
        return {"answer": "I couldn't find supporting material in Nayya AI's currently indexed legal library. I won't invent a legal provision or citation. Try a more specific question or add an authoritative legal document to the knowledge base.",
                "sources": [], "limitations": ["No relevant indexed source was retrieved.", "This is legal information, not a substitute for advice from a qualified Indian advocate."]}
    answer = ("I found the following potentially relevant material in the indexed library. "
              "The excerpts below are evidence for further review; the current MVP does not yet perform full legal reasoning or verify whether a provision is current, amended, stayed or overruled. "
              "Please read the cited source before relying on it.")
    return {"answer": answer, "sources": sources,
            "limitations": ["Keyword retrieval is being used; semantic and reranked retrieval are not yet enabled.",
                           "The source collection may be incomplete or outdated.",
                           "This is legal information, not a substitute for advice from a qualified Indian advocate."]}
