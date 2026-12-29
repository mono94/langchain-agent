from dataclasses import field
from typing import List
from pydantic import BaseModel, Field



from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

class source(BaseModel):
   """scheme for a source by a agent"""

   url:str=Field(description="The url of the source")


class AgentResponse(BaseModel):
   """scheme for agent response with ans and sources"""

   answer:str=Field(description="The agent's ans to the query")
   sources: List[source]= Field(default_factory=list, description="list of sources used to agent ans")




llm=ChatOpenAI(model="gpt-4o-mini")
tools=[TavilySearch()]
agent=create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from lanchain-agent!")
    result=agent.invoke({"messages":HumanMessage(content="List down top 5 devops job opeenings on Linkedin")})
    print(result)


if __name__ == "__main__":
    main()