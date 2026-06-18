from crewai import Crew, Process
from tasks import research_task, write_task
from agent import researcher, writer

def run_research_crew(topic: str) -> str:
    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, write_task],
        process=Process.sequential,
    )

    result = crew.kickoff(inputs={"topic": topic})
    return str(result)


def main():
    topic = input("Please Enter your Topic: ")
    print("#####################")
    print(run_research_crew(topic))


if __name__ == "__main__":
    main()
