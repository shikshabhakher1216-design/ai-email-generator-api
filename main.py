from fastapi import FastAPI
from schemas import EmailRequest
from llm import generate_email_content

app = FastAPI(
    title="AI Email Generator API",
    description="A modular API that generates professional emails using FastAPI, LangChain, and Groq.",
    version="1.0.0"
)

@app.post("/generate_email", summary="Generate an AI-powered email")
async def generate_email(request: EmailRequest):
    # Pass individual fields from the parsed request schema to our logic function
    email_text = generate_email_content(
        recipient=request.recipient,
        subject=request.subject,
        purpose=request.purpose,
        tone=request.tone
    )
    
    return {"generated_email": email_text}

if __name__ == "_main_":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)