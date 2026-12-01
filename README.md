\# Day 02 – AI Document Research Agent



A local Retrieval-Augmented Generation (RAG) application built with Python, Ollama, and Qwen3.



\## Features



\- Read PDF and TXT documents.

\- Extract text from PDF pages.

\- Search multiple documents.

\- Retrieve relevant passages using TF-IDF.

\- Rank passages using cosine similarity.

\- Generate answers using a local Qwen3 model.

\- Display source document names and PDF page numbers.

\- Reject questions unsupported by the available documents.



\## Technologies



\- Python 3.13

\- Ollama

\- Qwen3 4B Instruct

\- PyPDF

\- Scikit-learn

\- TF-IDF

\- Cosine Similarity



\## Project Structure



```text

day02-document-research-agent/

├── documents/

│   ├── sample.pdf

│   └── sample.txt

├── ai-env/

├── main.py

├── document\_reader.py

├── retriever.py

├── answer\_generator.py

├── test\_reader.py

├── test\_retriever.py

├── create\_sample\_pdf.py

├── README.md

└── .gitignore

```



\## Installation



1\. Install Python.

2\. Install Ollama from https://ollama.com.

3\. Download the model:



```powershell

ollama pull qwen3:4b-instruct

```



4\. Create and activate a virtual environment:



```powershell

python -m venv ai-env

.\\ai-env\\Scripts\\Activate.ps1

```



5\. Install dependencies:



```powershell

pip install ollama pypdf scikit-learn reportlab

```



\## Run the application



```powershell

python main.py

```



Place PDF and TXT documents in the `documents` directory before starting the application.



\## Example



Question: What is Retrieval-Augmented Generation?



Answer: RAG allows an AI system to retrieve relevant information from documents before generating an answer.



Sources: sample.pdf, Page 1.



\## Limitations



\- Scanned PDFs require OCR.

\- TXT documents do not have PDF page numbers.

\- Retrieval uses TF-IDF rather than semantic embeddings.

\- Source citations identify retrieved passages, but do not independently prove every generated claim.

\- The application uses a local language model.



\## Author



GitHub: https://github.com/cybertraining07

