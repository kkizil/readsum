# readsum

A simple Python tool to analyze PDF files and generate reading summaries.

## Overview

`readsum` (short for "reading summary") scans all PDF files in a directory, counts the number of pages and words in each file, and generates a formatted summary report.

## Features

- Automatically finds all PDF files in the current directory
- Counts pages and words for each PDF
- Generates a formatted table with statistics
- Provides totals for all PDFs combined
- Exports results to a text file for easy reference

## Installation

1. Ensure you have Python 3.6 or higher installed

2. Install the required dependency:
```bash
pip install pypdf
```

## Usage

1. Navigate to the directory containing your PDF files:
```bash
cd /path/to/your/pdfs
```

2. Run the script:
```bash
python readsum.py
```

3. View the generated `reading_summary.txt` file in the same directory

## Output Format

The script creates a file named `reading_summary.txt` with a formatted table:

```
================================================================================
READING SUMMARY
================================================================================

PDF File                                                Pages          Words
--------------------------------------------------------------------------------
document1.pdf                                              10          5,234
document2.pdf                                              25         12,567
research_paper.pdf                                         15          8,901
--------------------------------------------------------------------------------
TOTAL                                                      50         26,702
================================================================================
```

## Requirements

- Python 3.6+
- pypdf

## Error Handling

If a PDF file cannot be processed (corrupted, encrypted, etc.), the script will display an error message and continue processing other files, counting 0 pages and 0 words for the problematic file.

## License

This tool is provided as-is for personal and educational use.
