from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
import openai
import os

class RAGService:
    def __init__(self):
        self.qdrant = QdrantClient(host="localhost", port=6333)
        self.collection_name = "company_info"
        self._ensure_collection()

    def _ensure_collection(self):
        if not self.qdrant.collection_exists(self.collection_name):
            self.qdrant.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=1536, distance=Distance.COSINE)
            )

    def search_company_info(self, query: str, top_k: int = 5) -> list:
        """
        企業情報検索
        - OpenAIでクエリ埋め込み
        - Qdrantで検索
        """
        # 埋め込み生成
        response = openai.Embedding.create(
            input=query,
            model="text-embedding-ada-002"
        )
        query_vector = response['data'][0]['embedding']

        # 検索
        results = self.qdrant.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=top_k
        )

        return [{"company_id": hit.payload.get("company_id"), "text": hit.payload.get("text"), "score": hit.score} for hit in results]

    def add_company_info(self, company_id: int, text: str):
        """
        企業情報追加（インデックス作成用）
        """
        response = openai.Embedding.create(
            input=text,
            model="text-embedding-ada-002"
        )
        vector = response['data'][0]['embedding']

        self.qdrant.upsert(
            collection_name=self.collection_name,
            points=[{
                "id": company_id,  # 仮ID
                "vector": vector,
                "payload": {"company_id": company_id, "text": text}
            }]
        )