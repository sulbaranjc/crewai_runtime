from crewai import Crew
from agents.admin_agent import create_admin_agent
from tasks.admin_tasks import create_list_files_task

def main():
    agent = create_admin_agent()
    task = create_list_files_task(agent)

    crew = Crew(
        agents=[agent],
        tasks=[task]
    )

    crew.kickoff()

if __name__ == "__main__":
    main()