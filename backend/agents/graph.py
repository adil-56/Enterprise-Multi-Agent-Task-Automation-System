from langgraph.graph import StateGraph, END
from backend.agents.state import GraphState
from backend.agents.planner import planner_node
from backend.agents.researcher import researcher_node
from backend.agents.analyst import analyst_node
from backend.agents.writer import writer_node
from backend.agents.reviewer import reviewer_node, review_router

def build_graph():
    workflow = StateGraph(GraphState)
    
    workflow.add_node("planner", planner_node)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("analyst", analyst_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("reviewer", reviewer_node)
    
    workflow.set_entry_point("planner")
    
    workflow.add_edge("planner", "researcher")
    workflow.add_edge("researcher", "analyst")
    workflow.add_edge("analyst", "writer")
    workflow.add_edge("writer", "reviewer")
    
    workflow.add_conditional_edges(
        "reviewer",
        review_router,
        {
            "writer": "writer",
            "end": END
        }
    )
    
    return workflow.compile()

agent_executor = build_graph()
