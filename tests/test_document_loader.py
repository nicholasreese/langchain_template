import unittest
from unittest.mock import MagicMock, patch
from src.ingestion.document_loader import load_documents

class TestDocumentLoader(unittest.TestCase):

    @patch('src.ingestion.document_loader.SimpleDirectoryReader')
    def test_load_documents(self, MockReader):
        # Setup mock
        mock_reader_instance = MockReader.return_value
        mock_docs = [MagicMock(text="doc1"), MagicMock(text="doc2")]
        mock_reader_instance.load_data.return_value = mock_docs

        # Test
        documents = load_documents("data/raw")

        # Assert
        MockReader.assert_called_with("data/raw")
        mock_reader_instance.load_data.assert_called_once()
        self.assertEqual(documents, mock_docs)

if __name__ == '__main__':
    unittest.main()
