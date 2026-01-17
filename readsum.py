#!/usr/bin/env python3
"""
readsum - Reading Summary Tool
Analyzes all PDF files in the current directory and generates a summary report.
"""

import os
from pathlib import Path
from pypdf import PdfReader


def count_pdf_stats(pdf_path):
    """
    Count pages and words in a PDF file.

    Args:
        pdf_path: Path to the PDF file

    Returns:
        tuple: (page_count, word_count)
    """
    try:
        reader = PdfReader(pdf_path)
        page_count = len(reader.pages)

        word_count = 0
        for page in reader.pages:
            text = page.extract_text()
            if text:
                words = text.split()
                word_count += len(words)

        return page_count, word_count
    except Exception as e:
        print(f"Error processing {pdf_path.name}: {e}")
        return 0, 0


def main():
    """Main function to process PDFs and generate summary."""
    current_dir = Path.cwd()
    pdf_files = sorted(current_dir.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found in the current directory.")
        return

    results = []
    total_pages = 0
    total_words = 0

    print("Processing PDF files...")
    for pdf_file in pdf_files:
        print(f"  Processing: {pdf_file.name}")
        pages, words = count_pdf_stats(pdf_file)
        results.append((pdf_file.name, pages, words))
        total_pages += pages
        total_words += words

    # Create the output table
    output_file = current_dir / "reading_summary.txt"

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("READING SUMMARY\n")
        f.write("=" * 80 + "\n\n")

        # Table header
        f.write(f"{'PDF File':<50} {'Pages':>10} {'Words':>15}\n")
        f.write("-" * 80 + "\n")

        # Table rows
        for filename, pages, words in results:
            f.write(f"{filename:<50} {pages:>10} {words:>15,}\n")

        # Totals
        f.write("-" * 80 + "\n")
        f.write(f"{'TOTAL':<50} {total_pages:>10} {total_words:>15,}\n")
        f.write("=" * 80 + "\n")

    print(f"\nSummary saved to: {output_file}")
    print(f"Total PDFs processed: {len(pdf_files)}")
    print(f"Total pages: {total_pages}")
    print(f"Total words: {total_words:,}")


if __name__ == "__main__":
    main()
