from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

# load the env variable
load_dotenv()

llm = Groq(id='llama-3.3-70b-versatile', temperature=0)

web_agent = Agent(
    name="Web Agent",
    role="Search the web for information",
    model=llm,
    tools=[DuckDuckGoTools()],
    instructions="Always include sources",
    markdown=True,
)

finance_agent = Agent(
    name="Finance Agent",
    role="Get financial data",
    model=llm,
    tools=[YFinanceTools()],
    instructions="Use tables to display data",
    markdown=True,
)

agent_team = Agent(
    name="Web & Finance Agent",
    role="Search the web for information and get financial data",
    model=llm,
    tools=[
        DuckDuckGoTools(),
        YFinanceTools()
    ],
    instructions=[
        "Always include sources when searching the web",
        "Use tables to display financial data",
        "When asked about companies, provide both web research and financial data"
    ],
    markdown=True,
)


#prompt the agent team
agent_team.print_response("What's the market outlook and financial performance of AI semiconductor company")