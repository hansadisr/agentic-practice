# main.py
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

researcher = Agent(
    role="Senior Research Analyst",
    goal="Find 5 key facts about the given topic",
    backstory="You are a meticulous researcher who only reports verified facts.",
    verbose=True
)

writer = Agent(
    role="Content Writer",
    goal="Turn research into an engaging short blog post",
    backstory="You write clear, punchy blog posts for a general audience.",
    verbose=True
)

research_task = Task(
    description="Research key facts about: {topic}",
    expected_output="5 bullet points of verified facts.",
    agent=researcher
)

writing_task = Task(
    description="Write a 200-word blog post about {topic} using the research provided.",
    expected_output="A complete blog post with a title and 2-3 short paragraphs.",
    agent=writer,
    context=[research_task]   # ← gives writer access to research_task's output
)

crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff(inputs={"topic": "the history of Sri Lankan tea exports"})
print(result)