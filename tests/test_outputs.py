import os
import pandas as pd
import pytest

OUTPUT_PATH = "output/cleaned_data.csv"

def test_save_cleaned_data_to_output_folder():
    """
    Verifies the instruction.md success criterion: 
    'Save the cleaned data to the output folder.'
    Ensures that the target output directory and artifact exist.
    """
    assert os.path.exists(OUTPUT_PATH), "The cleaned data file was not found in the output folder."

def test_result_is_correct_and_well_formatted():
    """
    Verifies the instruction.md success criterion: 
    'The result should be correct and well-formatted.'
    Checks that the file is valid CSV, matches standard column lengths, 
    and contains no corrupted lines.
    """
    try:
        df = pd.read_csv(OUTPUT_PATH)
    except Exception as e:
        pytest.fail(f"Failed to read the output file as a valid CSV: {e}")
        
    expected_columns = ["ip", "timestamp", "request_method", "status_code", "size"]
    assert list(df.columns) == expected_columns, f"CSV structure mismatch. Expected columns: {expected_columns}"
    assert len(df) > 0, "The output dataset must not be empty."
