from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from backend.agents.state import GraphState
from backend.core.config import settings
from backend.rag.vector_store import get_vector_store

def researcher_node(state: GraphState):
    print(f"--- RESEARCHER AGENT for Task {state['task_id']} ---")
    
    vector_store = get_vector_store()
    retriever = vector_store.as_retriever(search_kwargs={"k": 5})
    
    # Retrieve documents
    docs = retriever.invoke(state["user_request"])
    
    research_findings = []
    context_text = ""
    if docs:
        for doc in docs:
            research_findings.append({"source": doc.metadata.get("source", "Unknown"), "content": doc.page_content})
            context_text += f"\nSource: {doc.metadata.get('source', 'Unknown')}\n{doc.page_content}\n"
    else:
        context_text = "No internal documents found. Proceeding with general knowledge."
        research_findings.append({"source": "General Knowledge", "content": "Relying on pre-trained LLM knowledge as no specific context was found."})

    # Optional: We could use LLM to summarize the research here, but we will pass it to the Analyst
    
    return {"research_findings": research_findings, "current_agent": "researcher"}
