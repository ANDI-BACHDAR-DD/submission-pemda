import pytest
from unittest.mock import patch, MagicMock
from utils.extract import scrape_main, extract_data

@patch('utils.extract.requests.get')
def test_scrape_main_success(mock_get):
    # Mock response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.content = """
    <html>
        <div class="product-details">
            <h3 class="product-title">Test Product</h3>
            <span class="price">$10.00</span>
            <p>Rating: ⭐ 4.5 / 5</p>
            <p>3 Colors</p>
            <p>Size: M</p>
            <p>Gender: Men</p>
        </div>
    </html>
    """
    mock_get.return_value = mock_response

    # Run extraction for 1 page only to be fast
    products = scrape_main("http://test.com", start_page=1)
    
    # Assertions
    assert len(products) >= 1
    assert products[0]["Title"] == "Test Product"
    assert products[0]["Price"] == "$10.00"
    assert products[0]["Rating"] == "⭐ 4.5 / 5"
    assert products[0]["Colors"] == "3 Colors"
    assert products[0]["Size"] == "Size: M"
    assert products[0]["Gender"] == "Gender: Men"

@patch('utils.extract.requests.get')
def test_scrape_main_error(mock_get):
    mock_get.side_effect = Exception("Network Error")
    products = scrape_main("http://test.com")
    assert products == []
