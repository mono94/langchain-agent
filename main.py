
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch



llm=ChatOpenAI(model="gpt-4o-mini")
tools=[TavilySearch()]
agent=create_agent(model=llm, tools=tools)


def main():
    print("Hello from lanchain-agent!")
    result=agent.invoke({"messages":HumanMessage(content="List down top 5 devops job opeenings on Linkedin")})
    print(result)


if __name__ == "__main__":
    main()