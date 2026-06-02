from fastapi import FastAPI , Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch
import re
from pydantic import BaseModel

# initialze the FastAPI app
app = FastAPI(title = "Text Summarizer App" , description = "A simple text summarizer using HuggingFace Transformers" , version= "1.0")

# model and tokenizer 
model = T5ForConditionalGeneration.from_pretrained("./saved_summary_model")
tokenizer = T5Tokenizer.from_pretrained("./saved_summary_model")

# Device configuration
if torch.backends.mps.is_available():
    device =torch.device("mps")
elif torch.cuda.is_available():
    device =torch.device("cuda")
else:
    device =torch.device("cpu")

model.to(device)

# Template
templates = Jinja2Templates(directory=".")

#Input Schema 
class DialogueInput(BaseModel):
    dialogue: str
    

# Clean the input text    
def clean_data(text):
    text = re.sub(r"\r\n" , " " , text)
    text = re.sub(r"<.*?>" , " " , text)
    text = re.sub(r"<\s+" , " " , text)
    text = text.strip().lower()
    return text


def summaraize_dailogue(dailogue: str) -> str:

    dialogue = clean_data(dailogue)

    inputs = tokenizer(
        dialogue,
        padding="max_length",
        max_length=512,
        truncation=True,
        return_tensors="pt"
    ).to(device)

    targets = model.generate(
        input_ids=inputs["input_ids"],
        attention_mask=inputs["attention_mask"],
        max_length=150,
        num_beams=4,
        early_stopping=True
    )

    summary = tokenizer.decode(
        targets[0],
        skip_special_tokens=True
    )

    return summary


# Endpoints
@app.post("/summarize/")
async def summarize(dialogue_input: DialogueInput):
    summary = summaraize_dailogue(dialogue_input.dialogue)
    return {"summary": summary}
    
# @app.post("/summarize/")
# async def summarize(dialogue_input: DialogueInput):

#     summary = summaraize_dailogue(dialogue_input.dialogue)

#     print("SUMMARY =", repr(summary))

#     return {"summary": summary}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )