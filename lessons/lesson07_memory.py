from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
import os
memory=InMemorySaver()
llm=ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    model="openai/gpt-4.1-mini",
    max_tokens=200
    )
agent=create_react_agent(
    model=llm,
    tools=[],
    checkpointer=memory
)
config = {
    "configurable": {
        "thread_id": "conversation_1"
    }
}
response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "My name is Inderjot."
            }
        ]
    },
    config=config
)
print("Assistant:")
print(response["messages"][-1].content)
response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What is my name?"
            }
        ]
    },
    config=config
)
print()
print("Assistant:")
print(response["messages"][-1].content)