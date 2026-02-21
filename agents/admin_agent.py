from crewai import Agent
from config.settings import get_directory_tool
from tools.file_tools import create_folder, create_file, run_command


def create_admin_agent():
    dir_tool = get_directory_tool()

    return Agent(
        role="Administrador del servidor",
        goal="Gestionar el entorno de trabajo usando herramientas cuando sea necesario",
        backstory="Agente autónomo con acceso controlado al workspace.",
        tools=[dir_tool, create_folder, create_file, run_command],
        verbose=True
    )