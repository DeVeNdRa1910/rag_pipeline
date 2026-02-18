from langchain_community.document_loaders import DirectoryLoader, PyMuPDFLoader, PyPDFLoader
import os

# load all the file from the a directory

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# dir_path = os.path.join(BASE_DIR, "data", "pdf")

dir_loader = DirectoryLoader(
    "../data/pdf",
    glob="**/*.pdf", # pattern to match all the text files
    loader_cls=PyMuPDFLoader, # loader class to use
    show_progress=False
)

pdf_documents = dir_loader.load()

print(pdf_documents)