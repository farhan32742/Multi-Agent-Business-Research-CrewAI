from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from dotenv import load_dotenv

load_dotenv()

# ===== Tools =====
web_search_tool = SerperDevTool()
web_scrape_tool = ScrapeWebsiteTool()

toolkit = [web_search_tool, web_scrape_tool]


@CrewBase
class MyFirstCrewai:
    """Market Research CrewAI Project"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # ✅ Correct config variable names
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # ===== Agents =====
    @agent
    def market_research_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["market_research_agent"],
            tools=toolkit,
        )

    @agent
    def competitor_research_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["competitor_research_agent"],
            tools=toolkit,
        )

    @agent
    def analysis_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["analysis_agent"],
            tools=toolkit,
        )

    @agent
    def report_generation_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["report_generation_agent"],
        )

    # ===== Tasks =====
    @task
    def market_research_task(self) -> Task:
        return Task(
            config=self.tasks_config["market_research_task"],
        )

    @task
    def competitor_research_task(self) -> Task:
        return Task(
            config=self.tasks_config["competitor_research_task"],
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config["analysis_task"],
        )

    @task
    def report_generation_task(self) -> Task:
        return Task(
            config=self.tasks_config["report_generation_task"],
            output_file="outputs/market_research_report.md",
        )

    # ===== Crew =====
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
