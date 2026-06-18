# There are to many tools, which is used by CrewAI
# Importing crewAI tools
import os
from dotenv import load_dotenv
load_dotenv(override = True )

from crewai_tools import (
    DirectoryReadTool,
    FileReadTool,
    SerperDevTool,
    WebsiteSearchTool
)

SERPER_API_KEY  = os.getenv("SERPER_API_KEY")
tool = SerperDevTool()



