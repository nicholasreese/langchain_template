import unittest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
from src.api.deployment_api import app

class TestDeploymentAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    @patch('src.api.deployment_api.pipeline')
    def test_ask_endpoint(self, mock_pipeline):
        # Setup mock
        mock_pipeline.generate_answer.return_value = "Mocked answer"

        # Test
        response = self.client.get("/ask?query=test")

        # Assert
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"answer": "Mocked answer"})
        mock_pipeline.generate_answer.assert_called_with("test")

if __name__ == '__main__':
    unittest.main()
