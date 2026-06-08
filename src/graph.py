from langgraph.graph import StateGraph, END

from state import ArchitectState

from agents import (
    requirements_agent,
    architecture_agent,
    database_agent,
    backend_agent,
    frontend_agent,
    deployment_agent,
    final_report_agent
)

builder = StateGraph(ArchitectState)

# Nodes
builder.add_node(
    "requirements_agent",
    requirements_agent
)

builder.add_node(
    "architecture_agent",
    architecture_agent
)

builder.add_node(
    "database_agent",
    database_agent
)

builder.add_node(
    "backend_agent",
    backend_agent
)

builder.add_node(
    "frontend_agent",
    frontend_agent
)

builder.add_node(
    "deployment_agent",
    deployment_agent
)

builder.add_node(
    "final_report_agent",
    final_report_agent
)

# Entry Point
builder.set_entry_point(
    "requirements_agent"
)

# Flow
builder.add_edge(
    "requirements_agent",
    "architecture_agent"
)

builder.add_edge(
    "architecture_agent",
    "database_agent"
)

builder.add_edge(
    "database_agent",
    "backend_agent"
)

builder.add_edge(
    "backend_agent",
    "frontend_agent"
)

builder.add_edge(
    "frontend_agent",
    "deployment_agent"
)

builder.add_edge(
    "deployment_agent",
    "final_report_agent"
)

builder.add_edge(
    "final_report_agent",
    END
)

graph = builder.compile()