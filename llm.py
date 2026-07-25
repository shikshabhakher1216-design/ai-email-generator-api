import os
from fastapi import HTTPException
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

# Reusable PromptTemplate
email_template = """
You are a professional assistant. Write an email based on the following details:

Recipient: {recipient}
Subject: {subject}
Purpose: {purpose}
Tone: {tone}

Please ensure the email has a proper greeting, clear and concise body paragraphs reflecting the requested tone and purpose, and a professional sign-off. Do not include any extra introductory conversational text or conversational wrap-up text; output only the email content.
"""

prompt = PromptTemplate(
    input_variables=["recipient", "subject", "purpose", "tone"],
    template=email_template
)

def generate_email_content(recipient: str, subject: str, purpose: str, tone: str) -> str:
    if not os.getenv("GROQ_API_KEY"):
        raise HTTPException(
            status_code=500, 
            detail="GROQ_API_KEY environment variable is missing. Please set it before running the server."
        )
        
    try:
        # UPDATED: Using the active llama-3.1-8b-instant model
        llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.7)
        
        formatted_prompt = prompt.format(
            recipient=recipient,
            subject=subject,
            purpose=purpose,
            tone=tone
        )
        
        response = llm.invoke(formatted_prompt)
        return response.content.strip()
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating email from LLM: {str(e)}")