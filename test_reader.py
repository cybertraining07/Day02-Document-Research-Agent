
from document_reader import read_document

file_path = "documents/sample.pdf"

try:
    content = read_document(file_path)

    print("DOCUMENT READ SUCCESSFULLY")
    print("-" * 40)
    print(content)

except Exception as error:
    print(f"ERROR: {error}")
