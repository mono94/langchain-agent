from re import search
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()

def search_web(query: str) -> str:
         """
         Tool to search over internet
         Args:
            query: The query to search for
         Returns:
            The search results
         """
      #   return "tokio weather is sunny"
         print(f"Searching the web for {query}")
         return tavily.search(query)

llm=ChatOpenAI(model="gpt-4o-mini")
tools= [search_web]
agent=create_agent(model=llm, tools=tools)


def main():
    print("Hello from lanchain-agent!")
    result=agent.invoke({"messages":HumanMessage(content="List down top 5 devops job opeenings on Linkedin")})
    print(result)


if __name__ == "__main__":
    main()