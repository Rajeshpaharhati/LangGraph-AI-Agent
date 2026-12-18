#Step1: Setup Pydantic Model (Schema Validation)
from pydantic import BaseModel
from typing import List
class ReqState(BaseModel):
    model_name:str
    model_provider:str
    system_prompt:str
    messages:List[str]
    allow_search:bool


#Step2: Setup AI Agent from FrontEnd Request

from fastapi import FastAPI, HTTPException
from ai_agent import get_response_from_ai_agent
from langchain_openai.chat_models.base import OpenAIRateLimitError

ALLOWED_MODELS_NAME=["gpt-6.2-astra","gpt-6.1-sol","openai/gpt-oss-120b","openai/gpt-oss-20b"]

app=FastAPI(title="LangGraph AI Agent")

@app.post("/chat")
def chat_endpoint(request:ReqState):
    """
    API Endpoint to interact with the chatbot using LangGraph and search tools.
    It dynamically selects the model specified in the request 
    """
    if request.model_name not in ALLOWED_MODELS_NAME:
       raise HTTPException(
           status_code=400,
           detail="Invalid model name. Select a model from the available options.",
       )
    if request.model_provider.strip().lower() not in {"groq", "openai"}:
       raise HTTPException(status_code=400, detail="Unsupported model provider.")

    # create AI agent and get response it!
    llm_id=request.model_name
    query= request.messages
    allow_search=request.allow_search
    system_prompt=request.system_prompt
    provider=request.model_provider
    try:
        response=get_response_from_ai_agent(
            llm_id, query, allow_search, system_prompt, provider
        )
    except OpenAIRateLimitError as exc:
        raise HTTPException(
            status_code=429,
            detail=(
                "OpenAI rejected the request because the account has hit a rate "
                "limit or has no available API quota. Check the OpenAI project "
                "billing and usage limits, or select Groq."
            ),
        ) from exc
    return response

# run app and explore swagger UI
if __name__=="__main__":  
  import uvicorn
  uvicorn.run(app,host="127.0.0.1", port=9999)
