from langchain_core.documents import Document 
import os

doc = Document(
        page_content = "This is the main text contentn of page and I am using to create RAG",
        metadata = {
            "source": "example.txt",
            "pages": 4,
            "auther": "Rohit Mehra",
            "date_created": "2026-02-18"
        }
    )

os.makedirs("../data/text_files", exist_ok=True)

sample_text={
    "../data/text_files/python_intro.txt": """
        Python has become the go-to language for Generative AI (GenAI) because of its simplicity, flexibility, and massive 
        ecosystem of AI libraries. With frameworks like TensorFlow, PyTorch, and Transformers, Python makes it easy to build, 
        train, and deploy powerful generative models such as large language models and diffusion models. Its clean syntax 
        allows researchers and developers to prototype ideas quickly, while strong community support accelerates innovation. 
        In the GenAI space, Python acts as the backbone for model development, experimentation, automation, and integration 
        into real-world applications.

        LangChain is a powerful framework for building applications with large language models by connecting them to external 
        tools, data sources, and workflows. 
        
        It plays a key role in creating a Retrieval-Augmented Generation (RAG) pipeline, 
        where a model retrieves relevant information from a knowledge base before generating a response. In a typical RAG setup, 
        documents are embedded and stored in a vector database, user queries are converted into embeddings, and the most relevant 
        chunks are retrieved and passed to the language model as context. LangChain simplifies this process by providing components 
        for document loading, text splitting, embedding generation, vector storage integration, and prompt chaining. This makes 
        it easier to build intelligent, context-aware GenAI applications that deliver more accurate and up-to-date responses.
    """
}

for filepath, content in sample_text.items():
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)


from langchain_community.document_loaders import TextLoader
import os

# loader = TextLoader("data/text_files/python_intro.txt", encoding="utf-8")
# or

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# BASE_DIR is root directory of the project(for now it is path till rag_pipeline)

file_path = os.path.join(BASE_DIR, "data", "text_files", "python_intro.txt")
# here we are add some path location the BASE_DIR to reach the correct location of the text file
# It is like -> rag_pipline/data/text_files/python_intro.txt

loader = TextLoader(file_path, encoding="utf-8")

document = loader.load()

print(document)
