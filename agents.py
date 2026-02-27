# Importing libraries
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Debug check (you can remove later)

# CrewAI Imports
from crewai import Agent, LLM
from tools import search_tool, FinancialDocumentTool
# Initialize LLM
llm = LLM(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY")
)

# Financial Analyst Agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents and provide structured investment insights for: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are an experienced financial analyst with deep knowledge of markets, "
        "financial statements, and investment strategies. "
        "You provide realistic, data-backed financial insights."
    ),
    tools=[FinancialDocumentTool()],
    llm=llm,
    max_iter=2,
    allow_delegation=True
)
# Document Verifier Agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify whether the uploaded file is a valid financial document.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a compliance expert who carefully reviews financial documents "
        "to ensure they contain structured financial information."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)

# Investment Advisor Agent
investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide balanced and realistic investment recommendations based on the financial document.",
    verbose=True,
    backstory=(
        "You are a certified financial planner who provides ethical, realistic, "
        "and risk-aware investment advice."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)
# Risk Assessment Agent
risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Assess financial risk levels based on financial data.",
    verbose=True,
    backstory=(
        "You are a financial risk specialist who evaluates volatility, liquidity, "
        "debt exposure, and operational risk."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)