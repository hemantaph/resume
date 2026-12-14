from pathlib import Path

from pypdf import PdfWriter


def main():
    folder = Path(__file__).resolve().parent
    files = ["Cover_Letter.pdf", "CV.pdf", "Software_and_Research_Statement.pdf"]
    output = folder / "Combined_Application.pdf"

    writer = PdfWriter()
    for filename in files:
        writer.append(folder / filename)

    writer.write(output)
    print(f"Created {output} ({len(writer.pages)} pages)")


if __name__ == "__main__":
    main()
