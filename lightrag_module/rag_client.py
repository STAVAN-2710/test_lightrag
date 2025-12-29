"""
RAGClient - Simple wrapper for LightRAG
"""

import os
from pathlib import Path
from lightrag import LightRAG, QueryParam
from lightrag.llm.openai import gpt_4o_mini_complete, openai_embed
from lightrag_module import config


class RAGClient:
    """Simple wrapper for LightRAG operations"""

    def __init__(self):
        self.rag = None
        self.working_dir = config.WORKING_DIR
        os.environ["OPENAI_API_KEY"] = config.OPENAI_API_KEY

    async def initialize(self):
        """Initialize LightRAG instance"""
        from lightrag.kg.shared_storage import initialize_pipeline_status

        print(f"Initializing LightRAG in {self.working_dir}")

        self.rag = LightRAG(
            working_dir=str(self.working_dir),
            llm_model_func=gpt_4o_mini_complete,
            llm_model_name=config.LLM_MODEL,
            llm_model_max_async=config.MAX_ASYNC,
            embedding_func=openai_embed,
            chunk_token_size=config.CHUNK_SIZE,
            chunk_overlap_token_size=config.CHUNK_OVERLAP,
            top_k=config.TOP_K,
            enable_llm_cache=config.ENABLE_LLM_CACHE,
        )

        await self.rag.initialize_storages()
        await initialize_pipeline_status()
        print("LightRAG initialized successfully")

    async def insert_document(self, text: str):
        """Insert a single document into LightRAG"""
        if not self.rag:
            raise RuntimeError("RAGClient not initialized. Call initialize() first.")

        await self.rag.ainsert(text)

    async def query(self, question: str, mode: str = "hybrid") -> str:
        """Query LightRAG with a question"""
        if not self.rag:
            raise RuntimeError("RAGClient not initialized. Call initialize() first.")

        result = await self.rag.aquery(
            question,
            param=QueryParam(
                mode=mode,
                top_k=config.TOP_K,
                only_need_context=False,
            )
        )

        return result

    async def cleanup(self):
        """Cleanup and close connections"""
        if self.rag:
            await self.rag.finalize_storages()
            print("LightRAG finalized")
