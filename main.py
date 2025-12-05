import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool, FileReadTool

load_dotenv()

def run_crew(topic, api_key=None, model_name="gemini/gemini-2.5-flash"):
    # Tools
    search_tool = SerperDevTool()
    
    tools_list = [search_tool]
    if os.path.exists('knowledge_base.txt'):
        file_read_tool = FileReadTool(file_path='knowledge_base.txt')
        tools_list.append(file_read_tool)
    
    # LLM
    if not model_name.startswith("gemini/"):
        model_name = f"gemini/{model_name}"

    my_llm = LLM(
        model=model_name,
        api_key=api_key or os.getenv("GOOGLE_API_KEY")
    )

    # A1: The Planner/Decomposer Agent
    planner_agent = Agent(
        role='Query Planner',
        goal='Decompose a complex research question into 3-5 distinct, manageable sub-questions and an execution plan.',
        backstory='You are a master strategist and project manager. Your job is to structure complex inquiries for the research team.',
        verbose=False,
        allow_delegation=False,
        llm=my_llm
    )

    # A2: The Researcher Agent (Enhanced with RAG)
    researcher_agent = Agent(
        role='Lead Researcher',
        goal='Execute the search plan by finding the most relevant, up-to-date, and cited information for each sub-question.',
        backstory='You are a methodical information scientist. You never guess, you only cite verified external sources.',
        tools=tools_list,
        verbose=False,
        allow_delegation=False,
        llm=my_llm
    )

    # A3: The Critic/Auditor Agent (Enhanced with Delegation)
    critic_agent = Agent(
        role='Fact Checker and Critic',
        goal="Verify the Researcher's findings for factual accuracy, consistency, and completeness against the original plan.",
        backstory='You are a relentless auditor. You only pass verified, coherent, and fully cited information to the Synthesizer.',
        verbose=False,
        allow_delegation=True,
        llm=my_llm
    )

    # A4: The Synthesizer/Report Agent
    synthesizer_agent = Agent(
        role='Report Synthesizer',
        goal="Draft a comprehensive, professional, and well-structured report based ONLY on the verified information received.",
        backstory="You are a senior technical writer. Your reports are clear, professional, and directly address the user's core question.",
        verbose=False,
        allow_delegation=False,
        llm=my_llm
    )

    # Task 1: Planning
    plan_task = Task(
        description=f"Analyze the following research topic and break it down into 3-5 distinct, manageable sub-questions: '{topic}'. The output must be a clean, bulleted list of sub-questions.",
        expected_output='A clear, bulleted list of 3-5 sub-questions.',
        agent=planner_agent
    )

    # Task 2: Research
    research_task = Task(
        description="For each sub-question provided by the Planner, use the search tool to find 3-5 verified sources, and summarize the key findings, including citations. You can also check the local knowledge base if relevant.",
        expected_output='A summary of findings for each sub-question, clearly citing sources (URLs) where appropriate.',
        agent=researcher_agent
    )

    # Task 3: Critique
    critique_task = Task(
        description="Critically review the findings from the Lead Researcher. Check for contradictions, missing information relevant to the original topic, and verify that citations are present. If gaps exist, delegate a refinement task back to the Researcher.",
        expected_output='A final, verified block of text containing all necessary data points and citations, or a clear reason why the data needs more work (delegation).',
        agent=critic_agent
    )

    # Task 4: Synthesis
    synthesis_task = Task(
        description=f"Compile the verified information into a single, cohesive, professional report that directly answers the original research topic: '{topic}'. The report must be structured with headings, bullet points, and a summary section. IMPORTANT: Output ONLY the final report. Do NOT include any 'Thought', 'Reasoning', or internal monologue in the output.",
        expected_output='A final, well-formatted, professional research report in Markdown format without any internal thoughts.',
        agent=synthesizer_agent
    )

    # Crew
    project_crew = Crew(
        agents=[planner_agent, researcher_agent, critic_agent, synthesizer_agent],
        tasks=[plan_task, research_task, critique_task, synthesis_task],
        process=Process.sequential,
        verbose=False
    )

    result = project_crew.kickoff()
    
    # Post-processing
    result_str = str(result)
    if "Thought:" in result_str:
        import re
        result_str = re.sub(r'Thought:.*?(?=\n\n|\n#)', '', result_str, flags=re.DOTALL).strip()
        return result_str
        
    return result

if __name__ == "__main__":
    topic = "The projected economic and ethical impact of AI regulation in the EU and its effect on US-based tech companies."
    print(run_crew(topic))
