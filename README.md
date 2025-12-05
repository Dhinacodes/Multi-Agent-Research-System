# 🚀 Multi-Agent Research System

A powerful, autonomous research assistant powered by **CrewAI** and **Google Gemini**. This system employs a team of AI agents to plan, research, critique, and synthesize comprehensive reports on any given topic.

## ✨ Features

*   **Multi-Agent Architecture**:
    *   🧠 **Planner**: Decomposes complex topics into manageable sub-questions.
    *   🔍 **Researcher**: Conducts deep web searches using Serper Dev.
    *   🕵️ **Critic**: Validates findings and ensures factual accuracy.
    *   ✍️ **Synthesizer**: Compiles verified data into professional Markdown reports.
*   **Google Gemini Powered**: Utilizes the latest Gemini 1.5 and 2.5 models for high-speed, high-quality reasoning.
*   **RAG Capabilities**: Upload your own text files to the "Knowledge Base" to augment the agents' research with local context.
*   **Modern UI**: Built with Streamlit for a clean, responsive, and user-friendly experience.
*   **Dockerized**: Ready for deployment with a lightweight Docker container.

## 🛠️ Tech Stack

*   **Framework**: [CrewAI](https://crewai.com)
*   **LLM**: Google Gemini (via `langchain-google-genai`)
*   **Search**: Serper Dev API
*   **Frontend**: Streamlit
*   **Containerization**: Docker

## 🚀 Getting Started

### Prerequisites

You will need API keys for:
1.  **Google Gemini**: [Get it here](https://aistudio.google.com/)
2.  **Serper Dev**: [Get it here](https://serper.dev/)

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/multi-agent-research-system.git
    cd multi-agent-research-system
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment**:
    Create a `.env` file in the root directory and add your keys:
    ```env
    GOOGLE_API_KEY=your_google_api_key_here
    SERPER_API_KEY=your_serper_api_key_here
    ```

### Running the App

**Option A: Streamlit UI (Recommended)**
```bash
streamlit run app.py
```
Open your browser to `http://localhost:8501`.

**Option B: Command Line**
```bash
python main.py
```

**Option C: Docker**
```bash
docker build -t crewai-researcher .
docker run -p 8501:8501 crewai-researcher
```

## 📂 Project Structure

```
├── app.py              # Streamlit Frontend
├── main.py             # Core CrewAI Logic & Agents
├── requirements.txt    # Python Dependencies
├── Dockerfile          # Docker Configuration
├── .env                # API Keys (Not committed)
└── knowledge_base.txt  # RAG Context (Created on upload)
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
