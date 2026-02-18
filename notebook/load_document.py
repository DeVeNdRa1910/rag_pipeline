from langchain_community.document_loaders import TextLoader
import os

# loader = TextLoader("data/text_files/python_intro.txt", encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# BASE_DIR is root directory of the project(for now it is path till rag_pipeline)

file_path = os.path.join(BASE_DIR, "data", "text_files", "python_intro.txt")
# here we are add some path location the BASE_DIR to reach the correct location of the text file
# It is like -> rag_pipline/data/text_files/python_intro.txt

loader = TextLoader(file_path, encoding="utf-8")

document = loader.load()

print(document)
