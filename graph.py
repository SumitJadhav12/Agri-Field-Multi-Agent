from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
from agents import planner_agent, analysis_agent, planner_agent_action
from memory import retrieve_farm_history
from datetime import datetime

class AgentState(TypedDict):
    crop: str
    location: str
    sub_tasks: List[str]
    analysis: str
    intervention_plan: str
    final_report: str

def planner_node(state: AgentState):
    sub_tasks = planner_agent(state["crop"], state["location"])
    return {"sub_tasks": sub_tasks}

def analysis_node(state: AgentState):
    history = retrieve_farm_history(state["location"])
    analysis = analysis_agent(f"Monitoring {state['crop']} in {state['location']}", history)
    return {"analysis": analysis}

def intervention_node(state: AgentState):
    plan = planner_agent_action(state["analysis"])
    return {"intervention_plan": plan}

def report_node(state: AgentState):
    report = f"""
# 🌾 Agricultural Field Monitoring Report

**Crop:** {state['crop']}
**Location:** {state['location']}
**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Analysis Summary
{state['analysis']}

## Recommended Intervention Plan
{state['intervention_plan']}

## Conclusion
Early action is recommended based on current field conditions. Regular monitoring suggested.
"""
    return {"final_report": report}

def build_agri_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("planner", planner_node)
    workflow.add_node("analysis", analysis_node)
    workflow.add_node("intervention", intervention_node)
    workflow.add_node("report", report_node)

    workflow.add_edge(START, "planner")
    workflow.add_edge("planner", "analysis")
    workflow.add_edge("analysis", "intervention")
    workflow.add_edge("intervention", "report")
    workflow.add_edge("report", END)

    return workflow.compile()