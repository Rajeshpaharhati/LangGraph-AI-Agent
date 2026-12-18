# 🤖 LangGraph AI Agent

An interactive AI Agent application that allows users to create customized AI assistants by defining their own system prompts, selecting different LLM providers, and enabling web search capabilities.

Built with **Python, LangChain, LangGraph, FastAPI, Streamlit, and Tavily Search**, this project provides a simple interface for interacting with multiple AI models through a unified backend.

## 🚀 Features

- **Multiple LLM Providers:** Choose between OpenAI and Groq as your AI model providers.
- **Model Selection:** Select from supported models based on the chosen provider.
- **Custom System Prompts:** Define the role, behavior, and instructions of your AI agent.
- **Web Search Integration:** Enable Tavily Search to retrieve relevant information from the web.
- **Interactive User Interface:** Use a Streamlit frontend to configure and communicate with your AI agent.
- **REST API Backend:** FastAPI handles frontend requests and communicates with the AI agent.
- **Request Validation:** Pydantic validates incoming API requests.
- **Error Handling:** Handles API connection failures, unsupported models, and OpenAI rate-limit errors.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | AI agent creation and LLM integration |
| LangGraph | Agent workflow infrastructure |
| OpenAI | LLM provider |
| Groq | LLM provider |
| Tavily Search | Web search integration |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| Pydantic | Request validation |
| Uvicorn | ASGI server |
| Requests | Frontend-to-backend communication |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
LangGraph-AI-Agent/
│
├── ai_agent.py          # AI agent creation and LLM integration
│
├── backend.py           # FastAPI backend and API endpoints
│
├── frontend.py          # Streamlit user interface
│
├── requirements.txt     # Python dependencies
│
├── .env                 # API keys and environment variables
│
└── README.md            # Project documentation
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Rajeshpaharhati/LangGraph-AI-Agent.git
```

### 2. Navigate to the Project Directory

```bash
cd LangGraph-AI-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Install the Tavily LangChain integration if it is not already installed:

```bash
pip install langchain-tavily
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory of the project.

Add your API keys:

```env
OPENAI_API_KEY=your_openai_api_key
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

**Get your API keys:**

- OpenAI: https://platform.openai.com/api-keys
- Groq: https://console.groq.com/keys
- Tavily: https://app.tavily.com/

Make sure you never commit your `.env` file or expose your API keys publicly.

## ▶️ Running the Application

The application consists of two components: a FastAPI backend and a Streamlit frontend.

Both components must be running simultaneously.

### Step 1: Start the Backend

Open your first terminal and execute:

```bash
python backend.py
```

The FastAPI server will start at:

```text
http://127.0.0.1:9999
```

You can explore the interactive API documentation through Swagger UI:

```text
http://127.0.0.1:9999/docs
```

### Step 2: Start the Frontend

Open another terminal, activate the virtual environment, and execute:

```bash
streamlit run frontend.py
```

The Streamlit application will be available at:

```text
http://localhost:8501
```

### Step 3: Interact with Your AI Agent

1. Enter a custom system prompt to define your agent's role.
2. Select an LLM provider (OpenAI or Groq).
3. Choose an available AI model.
4. Enable or disable web search.
5. Enter your question.
6. Click **Ask Agent!**
7. View the generated AI response.

## 🧠 How It Works

The application follows a simple frontend-backend-agent architecture.

```text
             USER
               |
               ▼
       STREAMLIT FRONTEND
          frontend.py
               |
               | HTTP POST Request
               ▼
         FASTAPI BACKEND
           backend.py
               |
               | Request Validation
               ▼
          PYDANTIC MODEL
             ReqState
               |
               ▼
           AI AGENT
           ai_agent.py
               |
        ┌──────┴──────┐
        |             |
        ▼             ▼
    OPENAI           GROQ
        |             |
        └──────┬──────┘
               |
       Optional Web Search
               |
               ▼
         TAVILY SEARCH
               |
               ▼
         AI RESPONSE
               |
               ▼
       STREAMLIT FRONTEND
               |
               ▼
             USER
```

### Component Responsibilities

**1. Frontend (`frontend.py`)**

The Streamlit frontend provides an interactive interface where users can configure their AI agents, select models, define system prompts, and submit queries.

It sends user requests to the FastAPI backend using HTTP POST requests.

**2. Backend (`backend.py`)**

The FastAPI backend receives requests from the frontend and validates them using the Pydantic `ReqState` model.

It checks the selected model and provider before forwarding the request to the AI agent.

**3. AI Agent (`ai_agent.py`)**

This module handles the core AI functionality.

It dynamically initializes the selected LLM provider, configures the Tavily Search tool when web search is enabled, creates an AI agent using LangChain's `create_agent`, and returns the generated response.

## 🔌 API Documentation

The backend exposes the following REST API endpoint.

### POST `/chat`

This endpoint accepts user instructions and configuration parameters and returns the AI-generated response.

**Request Body:**

```json
{
    "model_name": "openai/gpt-oss-120b",
    "model_provider": "Groq",
    "system_prompt": "Act as a helpful Python programming assistant.",
    "messages": [
        "Explain Python decorators with examples."
    ],
    "allow_search": true
}
```

**Response:**

Returns the generated AI response as a JSON string.

**Supported Providers and Models:**

| Provider | Available Models |
|---|---|
| Groq | `openai/gpt-oss-120b` |
| Groq | `openai/gpt-oss-20b` |
| OpenAI | `gpt-6.2-astra` |
| OpenAI | `gpt-6.1-sol` |

Model availability depends on the provider's API access and account configuration.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | OpenAI API authentication |
| `GROQ_API_KEY` | Groq API authentication |
| `TAVILY_API_KEY` | Tavily Search authentication |
| `AI_AGENT_API_URL` | Optional frontend backend URL override |

The default backend URL is:

```text
http://127.0.0.1:9999/chat
```

## ⚠️ Error Handling

The application includes basic error handling for common situations:

- Invalid model selection returns HTTP 400.
- Unsupported LLM providers return HTTP 400.
- OpenAI rate-limit or quota errors return HTTP 429.
- Backend connection failures are displayed in the Streamlit interface.
- Failed API requests display the corresponding error details.

## 🔮 Future Improvements

Some features that could make this project even more powerful:

- [ ] Conversation history and persistent chat memory.
- [ ] Streaming AI responses.
- [ ] Support for additional LLM providers.
- [ ] Multiple specialized AI agents.
- [ ] LangGraph-based multi-agent workflows.
- [ ] User authentication and authorization.
- [ ] Deployment using Docker and cloud platforms.
- [ ] File upload and document-based question answering (RAG).

## 👨‍💻 Author

**Rajesh Pal**

Full Stack Developer | AI & Generative AI Enthusiast

- GitHub: [@Rajeshpaharhati](https://github.com/Rajeshpaharhati)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Contributions, suggestions, and feedback are always welcome.**
