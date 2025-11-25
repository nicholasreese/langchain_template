import unittest
from unittest.mock import MagicMock, patch
import numpy as np
from src.retrieval.retrieval import VectorRetriever, Document

class TestVectorRetriever(unittest.TestCase):

    @patch('src.retrieval.retrieval.SentenceTransformer')
    @patch('src.retrieval.retrieval.faiss')
    def test_retriever_returns_relevant_documents(self, mock_faiss, mock_sentence_transformer):
        # Setup mock
        mock_model = mock_sentence_transformer.return_value
        # Mock encoding: 2 docs, dimension 3
        mock_model.encode.return_value = np.array([[0.1, 0.2, 0.3], [0.4, 0.5, 0.6]])
        
        mock_index = mock_faiss.IndexFlatL2.return_value
        # Mock search: return index 1 (second doc) as closest
        mock_index.search.return_value = (np.array([[0.1]]), np.array([[1]]))

        retriever = VectorRetriever()
        docs = ["LangChain is about pipelines.", "LlamaIndex is about retrieval"]
        retriever.build_index(docs)
        
        # Test
        results = retriever.search("What is Langchain?")
        
        # Assert
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].page_content, "LlamaIndex is about retrieval")
        mock_model.encode.assert_called()
        mock_index.add.assert_called()
        mock_index.search.assert_called()

if __name__ == '__main__':
    unittest.main()