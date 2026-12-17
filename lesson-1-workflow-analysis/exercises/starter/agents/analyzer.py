"""
Task Analyzer Agent - Lesson 1

Your Focus: Implement this agent completely to learn the agent pattern.
The coordinator and validator agents follow this same structure - you'll observe those.

Learning Goals:
- ADK LlmAgent initialization
- Prompt engineering for structured output
- Fallback mechanism for production robustness
- Task decomposition logic
"""

from typing import Dict, List, Any, Optional
import logging
import json
import os

# ADK imports (with fallback for students without GCP)
try:
    from google.adk.agents import LlmAgent
    from google import genai
    import vertexai
    ADK_AVAILABLE = True
except ImportError:
    ADK_AVAILABLE = False

from utils.workflow import TaskRequest, AnalysisResult, TaskComponent


logger = logging.getLogger(__name__)


class TaskAnalyzer:
    """
    Agent responsible for analyzing and decomposing complex tasks.

    Pattern: LLM-based intelligent analysis with rule-based fallback
    """

    def __init__(self, project_id: str):
        """Initialize the Task Analyzer agent with ADK."""
        self.project_id = project_id
        self.adk_available = ADK_AVAILABLE
        self.client = None
        self.llm_agent = None

        # TODO 1: Initialize ADK LlmAgent if available
        if self.adk_available:
            try:
                # TODO 1a: Initialize Vertex AI
                # Hint: vertexai.init(project=project_id, location=os.getenv("LOCATION", "global"))
                pass

                # TODO 1b: Create genai.Client
                # Hint: genai.Client(vertexai=True, project=..., location=...)
                pass

                # TODO 1c: Create LlmAgent
                # Hint: LlmAgent(name="task_analyzer", model=os.getenv("MODEL_NAME", "gemini-3.8-flash"), instruction="...")
                # The instruction should describe the agent's role in task decomposition
                pass

            except Exception as e:
                logger.warning(f"Failed to initialize ADK: {e}")
                self.adk_available = False

        logger.info(f"TaskAnalyzer initialized (ADK available: {self.adk_available})")

    def analyze_task(self, task_request: TaskRequest) -> AnalysisResult:
        """
        Analyze a task and break it into components.

        This is the main entry point - routes to ADK or rule-based analysis.
        """
        print(f"🔍 Analyzing task: {task_request.description[:50]}...")

        if self.adk_available and self.llm_agent is not None:
            return self._analyze_with_adk(task_request)
        else:
            return self._analyze_with_rules(task_request)

    def _analyze_with_adk(self, task_request: TaskRequest) -> AnalysisResult:
        """
        Use ADK LlmAgent for intelligent analysis.

        TODO 2: Implement LLM-based task analysis
        """
        # TODO 2a: Create a structured prompt
        # Your prompt should ask the LLM to:
        # - Break down the task into 3-7 components
        # - Identify dependencies between components
        # - Estimate hours for each component
        # - Assess complexity (0.0-1.0 scale)
        # - Identify potential risks
        #
        # Request JSON output format for easy parsing

        analysis_prompt = f"""
        Analyze this task and break it down into manageable components:

        Task: {task_request.description}
        Complexity: {task_request.complexity_level}
        Deadline: {task_request.deadline_days} days

        Provide a JSON response with:
        {{
            "components": [
                {{
                    "name": "Component name",
                    "description": "What this component involves",
                    "estimated_hours": 8,
                    "dependencies": ["other component names"],
                    "required_skills": ["skill1", "skill2"]
                }}
            ],
            "complexity_score": 0.5,
            "risk_factors": ["risk1", "risk2"]
        }}
        """

        # TODO 2b: Call the LLM agent
        # Hint: response = self.llm_agent.generate(analysis_prompt)
        # The response will have a .content attribute with the text
        print("❌ TODO 2b: Call self.llm_agent.generate()")
        return self._create_placeholder_analysis(task_request)

        # TODO 2c: Parse the JSON response
        # Hint: analysis_data = json.loads(response.content)
        # Then convert to TaskComponent and AnalysisResult objects

        # TODO 2d: Create and return AnalysisResult
        # Build the AnalysisResult from parsed data

    def _analyze_with_rules(self, task_request: TaskRequest) -> AnalysisResult:
        """
        Rule-based fallback analysis.

        TODO 3: Implement pattern-based task decomposition
        """
        print("📋 Using rule-based analysis (ADK not available)")

        description = task_request.description.lower()
        components = []

        # TODO 3a: Implement pattern detection
        # Create components based on keywords found in the description
        # Example patterns provided - add at least 3 more:

        # Pattern 1: Planning (provided as example)
        if "plan" in description or "organize" in description:
            components.append(TaskComponent(
                name="Planning Phase",
                description="Initial planning and requirement gathering",
                estimated_hours=8,
                dependencies=[],
                required_skills=["project management", "analysis"]
            ))

        # TODO 3b: Add venue pattern
        # if "venue" in description:
        #     components.append(TaskComponent(...))

        # TODO 3c: Add catering pattern
        # if "catering" in description or "food" in description:
        #     components.append(TaskComponent(...))

        # TODO 3d: Add activity pattern
        # if "activity" in description or "activities" in description or "team" in description:
        #     components.append(TaskComponent(...))

        # Fallback: if no patterns matched, create generic component
        if not components:
            components.append(TaskComponent(
                name="Task Execution",
                description="Complete the requested task",
                estimated_hours=16,
                dependencies=[],
                required_skills=["general"]
            ))

        # TODO 4: Calculate complexity score
        # Base it on: number of components, keywords like "complex", "multiple", etc.
        # Scale: 0.0 (simple) to 1.0 (very complex)
        complexity_score = 0.5  # Replace with actual calculation

        # TODO 5: Identify risk factors
        # Look for warning signs: tight deadlines, many stakeholders, etc.
        risk_factors = []  # Replace with actual risk identification

        # Calculate total hours
        total_hours = sum(comp.estimated_hours for comp in components)

        # Build dependencies dict
        dependencies = {comp.name: comp.dependencies for comp in components}

        return AnalysisResult(
            components=components,
            dependencies=dependencies,
            estimated_total_hours=total_hours,
            complexity_score=complexity_score,
            risk_factors=risk_factors if risk_factors else ["No specific risks identified"]
        )

    def _create_placeholder_analysis(self, task_request: TaskRequest) -> AnalysisResult:
        """
        Placeholder for when TODOs are not yet implemented.
        Remove this method once you've completed the TODOs.
        """
        return AnalysisResult(
            components=[
                TaskComponent(
                    name="Placeholder Component",
                    description="Complete the TODOs to see real analysis",
                    estimated_hours=1,
                    dependencies=[],
                    required_skills=["implementation"]
                )
            ],
            dependencies={},
            estimated_total_hours=1,
            complexity_score=0.5,
            risk_factors=["TODOs not yet implemented"]
        )
