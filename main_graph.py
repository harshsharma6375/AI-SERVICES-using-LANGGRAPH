from langgraph.graph import StateGraph
from models.state import workflowState
from nodes.planner import planner_node
from nodes.data_fetch import data_fetch_node
from nodes.validation import validation_node
from nodes.approval import approval_node
from nodes.delivery import delivery_node

def build_graph():
    graph = StateGraph(workflowState)
    graph.add_node("planner", planner_node)
    graph.add_node("data_fetch", data_fetch_node)
    graph.add_node("validation", validation_node)
    graph.add_node("approval", approval_node)
    graph.add_node("delivery", delivery_node)

    graph.set_entry_point("planner")
    graph.add_edge("planner", "data_fetch")
    graph.add_edge("data_fetch", "validation")
    graph.add_edge("validation", "approval")
    graph.add_edge("approval", "delivery")

    graph.set_finish_point("delivery")
    
    return graph.compile()