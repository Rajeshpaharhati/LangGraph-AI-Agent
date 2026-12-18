
from dotenv import load_dotenv
from langchain.agents import create_agent
load_dotenv()

#Step1: Setup API Keys for Groq, OpenAI and Tavily
import os

GROQ_API_KEY=os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY=os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY=os.environ.get("OPENAI_API_KEY")

#Step2: Setup LLM & Tools
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

openai_llm=ChatOpenAI(model="gpt-6.2-astra")    
groq_llm=ChatGroq(model="openai/gpt-oss-120b")



#Step3: Setup AI Agent with Search tool functionality
from langchain_core.messages.ai import AIMessage

system_prompt="Act as an AI chatbot who is smart and friendly"

def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
   provider = provider.strip().lower()
   if provider == "groq":
      llm=ChatGroq(model=llm_id)
   elif provider == "openai":
      llm=ChatOpenAI(model=llm_id)  
   else:
      raise ValueError(f"Unsupported provider: {provider}")
  
   tools=[TavilySearch(max_results=2)] if allow_search  else []   
   
   agent = create_agent(
       model=llm,
       tools=tools,
       system_prompt=system_prompt,
    )
 
   state={"messages":query}
   response = agent.invoke(state)
   messages=response.get("messages")
   ai_messages=[message.content for message in messages if isinstance(message,AIMessage)]

   return ai_messages[-1]