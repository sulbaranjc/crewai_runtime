import os
from dotenv import load_dotenv
from crewai_tools import DirectoryReadTool

load_dotenv()

def get_directory_tool():
    return DirectoryReadTool(directory="./workspace")