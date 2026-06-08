from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.3
)


def requirements_agent(state):

    idea = state["idea"]

    prompt = f"""
You are a senior business analyst.

Analyze the following software idea and create detailed requirements.

Software Idea:
{idea}

Generate:

1. Project Overview
2. User Roles
3. Functional Requirements
4. Non-Functional Requirements
5. Core Features

Be detailed and structured.
"""

    response = llm.invoke(prompt)

    print("\n[Requirements Agent Finished]")

    return {
        "requirements": response.content
    }


def architecture_agent(state):

    idea = state["idea"]
    requirements = state["requirements"]

    prompt = f"""
You are a senior software architect.

Software Idea:
{idea}

Requirements:
{requirements}

Design the system architecture.

Include:

1. Frontend Technology
2. Backend Technology
3. Database
4. Authentication Strategy
5. High-Level Architecture
6. Third Party Integrations

Provide a professional architecture plan.
"""

    response = llm.invoke(prompt)

    print("\n[Architecture Agent Finished]")

    return {
        "architecture": response.content
    }


def database_agent(state):

    idea = state["idea"]
    requirements = state["requirements"]
    architecture = state["architecture"]

    prompt = f"""
You are a database architect.

Software Idea:
{idea}

Requirements:
{requirements}

Architecture:
{architecture}

Design the database.

Include:

1. Main Tables
2. Relationships
3. Primary Keys
4. Foreign Keys
5. Important Fields

Provide the database design in a structured format.
"""

    response = llm.invoke(prompt)

    print("\n[Database Agent Finished]")

    return {
        "database_design": response.content
    }


def backend_agent(state):

    requirements = state["requirements"]
    architecture = state["architecture"]
    database_design = state["database_design"]

    prompt = f"""
You are a senior backend engineer.

Requirements:
{requirements}

Architecture:
{architecture}

Database:
{database_design}

Design the backend.

Include:

1. API Endpoints
2. Authentication Flow
3. Authorization Strategy
4. Business Logic Modules
5. Backend Folder Structure

Be detailed.
"""

    response = llm.invoke(prompt)

    print("\n[Backend Agent Finished]")

    return {
        "backend_design": response.content
    }


def frontend_agent(state):

    requirements = state["requirements"]
    architecture = state["architecture"]

    prompt = f"""
You are a senior frontend architect.

Requirements:
{requirements}

Architecture:
{architecture}

Design the frontend.

Include:

1. Pages
2. Layouts
3. Components
4. Navigation Flow
5. State Management
6. Frontend Folder Structure

Use modern frontend best practices.
"""

    response = llm.invoke(prompt)

    print("\n[Frontend Agent Finished]")

    return {
        "frontend_design": response.content
    }


def deployment_agent(state):

    architecture = state["architecture"]
    backend_design = state["backend_design"]
    frontend_design = state["frontend_design"]

    prompt = f"""
You are a DevOps architect.

Architecture:
{architecture}

Backend:
{backend_design}

Frontend:
{frontend_design}

Create a deployment strategy.

Include:

1. Frontend Hosting
2. Backend Hosting
3. Database Hosting
4. CI/CD
5. Monitoring
6. Security
7. Scalability

Be practical and realistic.
"""

    response = llm.invoke(prompt)

    print("\n[Deployment Agent Finished]")

    return {
        "deployment_plan": response.content
    }


def final_report_agent(state):

    idea = state["idea"]

    requirements = state["requirements"]

    architecture = state["architecture"]

    database_design = state["database_design"]

    backend_design = state["backend_design"]

    frontend_design = state["frontend_design"]

    deployment_plan = state["deployment_plan"]

    prompt = f"""
You are a software consulting expert.

Combine everything into one professional software architecture document.

Software Idea:
{idea}

Requirements:
{requirements}

Architecture:
{architecture}

Database Design:
{database_design}

Backend Design:
{backend_design}

Frontend Design:
{frontend_design}

Deployment Plan:
{deployment_plan}

Generate a final professional report.
"""

    response = llm.invoke(prompt)

    print("\n[Final Report Agent Finished]")

    return {
        "final_report": response.content
    }