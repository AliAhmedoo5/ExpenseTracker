import pytest
from unittest.mock import patch, MagicMock
from src.gemini_client import get_emoji_for_description

@patch('src.gemini_client.genai.GenerativeModel')
def test_get_emoji_for_description(mock_generative_model):
    mock_model_instance = MagicMock()
    mock_model_instance.generate_content.return_value.text = "🍔"
    mock_generative_model.return_value = mock_model_instance

    description = "Burger"
    emoji = get_emoji_for_description(description)
    
    assert emoji == "🍔"
