
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

output_file = "documents/sample.pdf"

pdf = canvas.Canvas(output_file, pagesize=letter)

text = pdf.beginText(50, 750)
text.setFont("Helvetica", 12)

lines = [
    "AI Agent Development",
    "",
    "An AI agent is a software system that uses artificial intelligence",
    "to perform tasks and make decisions.",
    "",
    "AI agents can use tools such as calculators, search engines,",
    "and document readers.",
    "",
    "Retrieval-Augmented Generation (RAG) allows an AI system",
    "to retrieve relevant information from documents before",
    "generating an answer.",
    "",
    "This project uses Python and the Qwen3 language model."
]

for line in lines:
    text.textLine(line)

pdf.drawText(text)
pdf.save()

print("PDF CREATED SUCCESSFULLY")
print(output_file)
