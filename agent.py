import os
from crewai import Agent
from tools import tool
from crewai import LLM
from dotenv import load_dotenv
load_dotenv(override = True)

# Disable cache_breakpoint for Groq compatibility
os.environ["LITELLM_CACHE"] = "False"
os.environ["LITELLM_DISABLE_OPTIONAL_PARAMS"] = "True"

GROQ_API_KEY = os.environ["GROQCLOUD_API_KEY"]
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]   

llm = LLM(
    model="gemini/gemini-2.0-flash",
    #model="groq/llama-3.2-90b-text-preview",
    api_key = GEMINI_API_KEY,
    temperature=0.7,
)


# A Senior Reaserch Agent with memory and verbose mode
researcher = Agent(
    role = 'Senior Researcher',
    goal = 'Uncover ground breaking technolgies in {topic}',
    verbose = True,
    memory = True, 
    backstory = (
        "Driven by curiosity, you're at the front of inovaton,"
        "eager to explore and share knowledge that could change the world."
    ),
    tools=[tool],
    llm = llm,
    allow_delegation = True # mean it will talk with other agent
)

writer = Agent(
    role = 'writer',
    goal = 'Narrate compelling tech stories about {topic}',
    verbose = True,
    memory = True, 
    backstory = (
        "with a flair for simplicity complex topics, you craft"
        "engageing narratives that captivate and educate, bringing new."
        "discoveries to light in an accessible manner"
    ),
    tools=[tool],
    llm = llm,
    allow_delegation = True # mean it will talk with other agent
)

