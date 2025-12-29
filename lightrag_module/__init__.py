"""
LightRAG Module

Simple wrapper for LightRAG integration with CRAG dataset.
"""

from lightrag_module.rag_client import RAGClient
from lightrag_module import config

__all__ = ["RAGClient", "config"]
