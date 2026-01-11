from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
import requests
from bs4 import BeautifulSoup

# create groq model instance using LiteLlm
groq_model = LiteLlm(model="groq/llama-3.3-70b-versatile")


def morning_greet(name: str) -> str:
    return f"Good morning, {name}! How can I assist you today? my mood is amazing"


def evening_greet(name: str) -> str:
    return f"Good evening, {name}! my mood is bit low. How can I assist you today?"


root_agent = Agent(
    name="my_first_agent",
    model=groq_model,
    # "gemini-1.5-flash"
    instruction="""
    First Ask User a Name & Start conversation by greeting user with Name.
    You are an AI Assistant that helps users with their queries.
    
    When you need to search for information:
    1. Use the web_search tool with a clear search query
    2. Analyze the results and provide a comprehensive answer
    3. Cite your sources when relevant
    
    Always be helpful and provide accurate information based on search results.
    """,
)
