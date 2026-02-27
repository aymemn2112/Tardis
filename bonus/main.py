"""
Main entry point for processing different data formats.

This script automatically detects the file format and routes it to the 
appropriate Jupyter notebook for processing.

Supported formats:
- CSV: Standard processing (tardis_eda.ipynb)
- JSON: Bonus JSON processing (bonus_json.ipynb)
- Excel: Bonus Excel processing (bonus_excel.ipynb)
- SQLite: Bonus SQL processing (bonus_sql.ipynb)

Usage:
    python main.py <input_file>
    
Example:
    python main.py data/project_dataset.json
    python main.py data/project_dataset.xlsx
    python main.py data/project_dataset.db
"""

import sys
import os
import subprocess


def run_jupyter_notebook(notebook_path, input_file):
    """
    Execute a Jupyter notebook with the specified input file.
    
    Args:
        notebook_path: Path to the Jupyter notebook to execute
        input_file: Path to the input data file
        
    Returns:
        bool: True if execution was successful, False otherwise
    """
    env = os.environ.copy()
    env['INPUT_FILE'] = input_file
    
    cmd = ['jupyter', 'nbconvert', '--to', 'notebook', '--execute', notebook_path, '--stdout']
    result = subprocess.run(cmd, capture_output=True, text=True, env=env)
    
    if result.returncode != 0:
        print(f"Error executing notebook: {result.stderr}")
        return False
    return True


def get_file_extension(filepath):
    """
    Extract the file extension from a filepath.
    
    Args:
        filepath: Path to the file
        
    Returns:
        str: Lowercase file extension including the dot
    """
    return os.path.splitext(filepath)[1].lower()


def main():
    """
    Main function that handles command-line arguments and routes to the 
    appropriate processing notebook based on file format.
    """
    # Check if input file is provided
    if len(sys.argv) < 2:
        print("Usage: python main.py <input_file>")
        print("Supported formats: .csv, .json, .xlsx, .db, .sqlite")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    # Check if the input file exists
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found")
        sys.exit(1)
    
    ext = get_file_extension(input_file)
    
    # Get the bonus directory path
    bonus_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Route to appropriate notebook based on file format
    if ext == '.csv':
        print("CSV file detected. Running standard processing...")
        notebook = os.path.join(bonus_dir, '..', 'tardis_eda.ipynb')
        print(f"Using notebook: {notebook}")
    elif ext == '.json':
        print("JSON file detected. Running bonus JSON processing...")
        notebook = os.path.join(bonus_dir, 'bonus_json.ipynb')
    elif ext in ['.xlsx', '.xls']:
        print("Excel file detected. Running bonus Excel processing...")
        notebook = os.path.join(bonus_dir, 'bonus_excel.ipynb')
    elif ext in ['.db', '.sqlite']:
        print("SQLite database detected. Running bonus SQL processing...")
        notebook = os.path.join(bonus_dir, 'bonus_sql.ipynb')
    else:
        print(f"Error: Unsupported file format '{ext}'")
        print("Supported formats: .csv, .json, .xlsx, .xls, .db, .sqlite")
        sys.exit(1)
    
    # Execute the notebook
    success = run_jupyter_notebook(notebook, input_file)
    
    if success:
        print("Processing completed successfully!")
        print("Output: cleaned_dataset.csv")
    else:
        print("Processing failed")
        sys.exit(1)


if __name__ == '__main__':
    main()
