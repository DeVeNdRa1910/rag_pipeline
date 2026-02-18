from langchain_community.document_loaders import DirectoryLoader, TextLoader
import os

# load all the file from the a directory

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dir_path = os.path.join(BASE_DIR, "data", "text_files")

dir_loader = DirectoryLoader(
    dir_path,
    glob="**/*.txt", # pattern to match all the text files
    loader_cls=TextLoader, # loader class to use
    loader_kwargs={"encoding": "utf-8"},
    show_progress=True
)

print(dir_loader)