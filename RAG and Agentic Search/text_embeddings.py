# Client Setup
from pathlib import Path
from dotenv import load_dotenv
import voyageai

load_dotenv()

client = voyageai.Client()

# Chunk by section
import re

def chunk_by_section(document_text):
    pattern = r"\n## "
    return re.split(pattern, document_text)

# Embedding Generation
def generate_embedding(text, model="voyage-3-large", input_type="query"):
    result = client.embed([text], model=model, input_type=input_type)

    return result.embeddings[0]

report_path = Path(__file__).resolve().with_name("report.md")
with report_path.open("r") as f:
    text = f.read()

chunks = chunk_by_section(text)

print(generate_embedding(chunks[0]))