from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter

INPUT_DIR = Path("/app/input")
OUTPUT_DIR = Path("/app/output")

OUTPUT_DIR.mkdir(exist_ok=True)

pdf_files = list(INPUT_DIR.glob("*.pdf"))

if not pdf_files:
    print("No PDF files found.")
    exit(0)

for pdf_file in pdf_files:
    print(f"Processing: {pdf_file.name}")

    reader = PdfReader(str(pdf_file))

    pdf_output_dir = OUTPUT_DIR / pdf_file.stem
    pdf_output_dir.mkdir(exist_ok=True)

    for page_num in range(len(reader.pages)):
        writer = PdfWriter()
        writer.add_page(reader.pages[page_num])

        output_file = pdf_output_dir / f"page_{page_num + 1}.pdf"

        with open(output_file, "wb") as f:
            writer.write(f)

        print(f"Created: {output_file}")

print("Done.")
