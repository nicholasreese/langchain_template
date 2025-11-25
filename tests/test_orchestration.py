import unittest
from unittest.mock import MagicMock, patch
from src.orchestration.orchestration import RAGPipeline

class TestRAGPipeline(unittest.TestCase):

    @patch('src.orchestration.orchestration.OpenAI')
    def test_generate_answer(self, MockOpenAI):
        # Setup mock
        mock_client = MockOpenAI.return_value
        mock_completion = MagicMock()
        mock_completion.choices[0].message.content = "This is the answer."
        mock_client.chat.completions.create.return_value = mock_completion

        mock_retriever = MagicMock()
        mock_doc = MagicMock()
        mock_doc.page_content = "Context info."
        mock_retriever.search.return_value = [mock_doc]

        pipeline = RAGPipeline(mock_retriever)
        
        # Test
        answer = pipeline.generate_answer("Question?")

        # Assert
        self.assertEqual(answer, "This is the answer.")
        mock_retriever.search.assert_called_with("Question?", top_k=3)
        mock_client.chat.completions.create.assert_called_once()

if __name__ == '__main__':
    unittest.main()
