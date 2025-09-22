import textwrap

from crewai import Task
from agents.data_analyst import data_analyst_agent


analysis_task = Task(
    agent=data_analyst_agent,
    description=textwrap.dedent("""
                Analyze the research data gathered about the topic: {topic}

                Your tasks:
                1. Review the comprehensive research findings
                2. Identify key patterns, trends, and insights
                3. Extract the most important facts and statistics
                4. Analyze relationships between different data points
                5. Highlight significant findings and their implications

                Provide a detailed analysis including:
                - Key insights and patterns identified
                - Important statistics and trends
                - Critical findings and their significance
                - Data relationships and correlations
                - Implications of the findings

                Your analysis should be thorough, objective, and focused on extracting
                actionable insights from the research data.
                """),
    expected_output="A comprehensive analysis report highlighting key insights, patterns, and findings from the research data, with clear explanations of their significance and implications."
)
