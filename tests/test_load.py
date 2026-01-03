import pytest
import pandas as pd
import os
from utils.load import load_csv

def test_load_csv(tmp_path):
    # Create dummy dataframe
    df = pd.DataFrame({
        "Title": ["Test"],
        "Price": [160000.0]
    })
    
    # Define output path
    output_file = tmp_path / "test_products.csv"
    
    # Run load
    load_csv(df, filename=str(output_file))
    
    # Check if file exists
    assert output_file.exists()
    
    # Check content
    loaded_df = pd.read_csv(output_file)
    assert not loaded_df.empty
    assert loaded_df["Title"].iloc[0] == "Test"
    assert loaded_df["Price"].iloc[0] == 160000.0

def test_load_csv_error():
    # Test with invalid path to trigger error (though pandas might handle it differently, 
    # but we want to ensure no crash)
    df = pd.DataFrame({"Title": ["Test"]})
    # Passing a directory as filename should fail
    load_csv(df, filename="/") 
    # If it doesn't raise exception (caught in function), it passes
