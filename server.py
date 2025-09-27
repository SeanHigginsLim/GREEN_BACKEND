from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
from huggingface_hub import login
from dotenv import load_dotenv
import os

load_dotenv()  # Reads .env file

hf_token = os.getenv("HF_TOKEN")

# 1. Set your Hugging Face access token
login(token=hf_token)

# Initialize FastAPI
app = FastAPI()

# Define input format
class Request(BaseModel):
    prompt: str

# Load LLaMA (use smaller model for testing, e.g. 7B or even distil variant)
generator = pipeline("text-generation", model="meta-llama/Llama-2-7b-chat-hf")

@app.get("/")
def read_root():
    return {"message": "Hello from GREEN backend!"}

@app.post("/generate")
def generate_text(req: Request):
    output = generator(req.prompt, max_length=200, num_return_sequences=1)
    return {"response": output[0]["generated_text"]}