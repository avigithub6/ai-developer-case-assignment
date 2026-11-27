
import json
import re
from pathlib import Path

import numpy as np
from fastembed import TextEmbedding
from rank_bm25 import BM25Okapi


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS_PATH = PROJECT_ROOT / "data" / "documents.json"


class HybridRetriever:
    """Hybrid BM25 and multilingual dense retrieval with RRF fusion."""

    def __init__(self, documents_path=DOCUMENTS_PATH):
        with open(documents_path, "r", encoding="utf-8") as file:
            self.documents = json.load(file)

        if not self.documents:
            raise ValueError("No documents found.")

        self.embedding_model = TextEmbedding(
            model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )

        self.tokens = [
            re.findall(r"\w+", doc["text"].lower())
            for doc in self.documents
        ]
        self.bm25 = BM25Okapi(self.tokens)

        # E5 models use passage prefixes for document embeddings.
        passages = [
            doc["text"] for doc in self.documents
        ]
        self.document_embeddings = np.asarray(
            list(self.embedding_model.embed(passages)),
            dtype=np.float32,
        )
        self.document_embeddings /= (
            np.linalg.norm(
                self.document_embeddings, axis=1, keepdims=True
            ) + 1e-12
        )

    @staticmethod
    def extract_session_year(query):
        match = re.search(r"20\d{2}-\d{2}", query)
        return match.group(0) if match else None

    def retrieve(self, query, top_k=5, session_year=None):
        if not query.strip():
            return []

        if session_year is None:
            session_year = self.extract_session_year(query)

        # Apply the session-year filter before ranking.
        candidate_indices = [
            i
            for i, doc in enumerate(self.documents)
            if (
                session_year is None
                or doc.get("session_year") == session_year
                or doc.get("session_year") is None
            )
        ]

        if not candidate_indices:
            return []

        # BM25 lexical ranking.
        query_tokens = re.findall(r"\w+", query.lower())
        bm25_scores = self.bm25.get_scores(query_tokens)

        bm25_ranked = sorted(
            candidate_indices,
            key=lambda i: bm25_scores[i],
            reverse=True,
        )

        # Multilingual dense ranking.
        query_embedding = np.asarray(
            list(
                self.embedding_model.embed(
                    [query]
                )
            )[0],
            dtype=np.float32,
        )
        query_embedding /= np.linalg.norm(query_embedding) + 1e-12

        dense_scores = self.document_embeddings @ query_embedding

        dense_ranked = sorted(
            candidate_indices,
            key=lambda i: dense_scores[i],
            reverse=True,
        )

        # Reciprocal Rank Fusion.
        rrf_scores = {}
        rrf_k = 60

        for ranking in (bm25_ranked, dense_ranked):
            for rank, index in enumerate(ranking, start=1):
                rrf_scores[index] = (
                    rrf_scores.get(index, 0.0)
                    + 1.0 / (rrf_k + rank)
                )

        final_indices = sorted(
            candidate_indices,
            key=lambda i: rrf_scores.get(i, 0.0),
            reverse=True,
        )[:top_k]

        results = []

        for index in final_indices:
            document = self.documents[index].copy()
            document["retrieval_score"] = round(
                rrf_scores[index], 6
            )
            document["citation"] = f"[{document['doc_id']}]"
            results.append(document)

        return results
