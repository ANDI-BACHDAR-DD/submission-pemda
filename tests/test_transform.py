from utils.transform import transform_data
import pandas as pd
import pytest

def test_transform_success():
    raw = [{
        "Title": "T-shirt",
        "Price": "$10",
        "Rating": "⭐ 4.5 / 5",
        "Colors": "3 Colors",
        "Size": "Size: M",
        "Gender": "Gender: Men",
        "Timestamp": "2024"
    }]

    df = transform_data(raw)

    assert not df.empty
    assert df["Price"].iloc[0] == 160000.0
    assert df["Rating"].iloc[0] == 4.5
    assert df["Colors"].iloc[0] == 3
    assert df["Size"].iloc[0] == "M"
    assert df["Gender"].iloc[0] == "Men"

def test_transform_dirty_data():
    raw = [
        {
            "Title": "Unknown Product",
            "Price": "$10",
            "Rating": "4.5",
            "Colors": "3",
            "Size": "M",
            "Gender": "Men",
            "Timestamp": "2024"
        },
        {
            "Title": "Valid Product",
            "Price": "Price Unavailable",
            "Rating": "Invalid Rating",
            "Colors": "3 Colors",
            "Size": "Size: L",
            "Gender": "Gender: Women",
            "Timestamp": "2024"
        }
    ]

    df = transform_data(raw)
    
    # "Unknown Product" should be removed
    # "Price Unavailable" should be removed
    # So both should be removed
    assert df.empty

def test_transform_duplicates():
    raw = [
        {
            "Title": "T-shirt",
            "Price": "$10",
            "Rating": "⭐ 4.5 / 5",
            "Colors": "3 Colors",
            "Size": "Size: M",
            "Gender": "Gender: Men",
            "Timestamp": "2024"
        },
        {
            "Title": "T-shirt",
            "Price": "$10",
            "Rating": "⭐ 4.5 / 5",
            "Colors": "3 Colors",
            "Size": "Size: M",
            "Gender": "Gender: Men",
            "Timestamp": "2024"
        }
    ]
    
    df = transform_data(raw)
    assert len(df) == 1

