"""
Lesson 6: Intelligent Parallelization with ADK Multi-Agent Systems
======================================================================

Learning Objective:
Understand ADK's ParallelAgent and SequentialAgent for concurrent execution patterns.

Time: ~60 minutes (4 TODOs x 15 min each)
Recording: 8-10 minutes

Pattern: ParallelAgent for concurrent execution + SequentialAgent for orchestration
Key Insight: ADK's ParallelAgent dramatically simplifies parallel workflows
"""

import os
import asyncio
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any

# ADK Imports
from google.adk.agents import LlmAgent, ParallelAgent, SequentialAgent
from google import genai


# ============================================================================
# TODO 1: Define Domain Models for Parallel Tasks
# ============================================================================

@dataclass
class ParallelTask:
    """
    Represents a task for parallel execution.

    TODO 1a: Define task properties
    """
    task_id: str
    task_type: str  # "processing" or "validation"
    content: str
    priority: int = 1

    def __post_init__(self):
        """
        TODO 1b: Validate task data
        - Ensure task_id is not empty
        - Ensure task_type is either "processing" or "validation"
        - Raise ValueError for invalid data
        """
        pass


@dataclass
class TaskResult:
    """
    Represents the result of processing a task.

    TODO 1c: Define result properties
    """
    task_id: str
    success: bool
    output: str
    processing_time: float = 0.0
    error: Optional[str] = None


# ============================================================================
# TODO 2: Build Specialized Worker Agents
# ============================================================================

class DataProcessorAgent(LlmAgent):
    """
    Processes data tasks.

    TODO 2a: Implement worker agent for data processing
    """

    def __init__(self, model: str = os.getenv("MODEL_NAME", "gemini-3.8-flash")):
        """
        TODO 2b: Initialize with system instructions
        - Set name, model, and instruction for data processing
        - Agent should transform and enrich data
        """
        instructions = """You are a data processing specialist.

        Transform and enrich input data:
        - Normalize formats
        - Extract key information
        - Add processing metadata

        Provide a brief summary of the processing performed.
        """

        super().__init__(
            name="data_processor",
            model=model,
            instruction=instructions
        )


class ValidatorAgent(LlmAgent):
    """
    Validates data tasks.

    TODO 2d: Implement validation worker agent
    """

    def __init__(self, model: str = os.getenv("MODEL_NAME", "gemini-3.8-flash")):
        """
        TODO 2e: Initialize validator with instructions
        - Set name, model, and instruction for validation
        - Agent should check data quality and completeness
        """
        pass


class AggregatorAgent(LlmAgent):
    """
    Aggregates results from parallel workers.

    TODO 2g: Implement aggregator agent
    """

    def __init__(self, model: str = os.getenv("MODEL_NAME", "gemini-3.8-flash")):
        """
        TODO 2h: Initialize aggregator with instructions
        - Set name, model, and instruction for aggregation
        - Agent should combine and analyze parallel results
        """
        pass


# ============================================================================
# TODO 3: Create Parallel Workflow with ADK Agents
# ============================================================================

def create_parallel_workflow(project_id: str, location: str) -> SequentialAgent:
    """
    TODO 3a: Build fan-out/fan-in workflow using ParallelAgent

    Architecture:
    1. Fan-out: ParallelAgent runs DataProcessor + Validator concurrently
    2. Fan-in: AggregatorAgent combines results from both
    3. SequentialAgent orchestrates: parallel → aggregation

    Steps:
    - Initialize genai.Client with vertexai=True (sets up global config)
    - Create processor, validator, aggregator agent instances
    - Create ParallelAgent(name="...", sub_agents=[processor, validator])
    - Create SequentialAgent(name="...", sub_agents=[parallel_stage, aggregator])
    - Return workflow
    """
    pass


# ============================================================================
# TODO 4: Demonstrate Parallel Pattern
# ============================================================================

async def demo_parallel_workflow():
    """
    TODO 4a: Demonstrate parallel workflow concepts

    Steps:
    - Get PROJECT_ID and LOCATION from environment
    - Create parallel workflow
    - Display workflow architecture
    - Show configured agents
    - Explain parallelization benefits
    """
    print("\n" + "=" * 70)
    print("🚀 ADK Parallel Agent Workflow Demo")
    print("=" * 70)

    # TODO 4b: Setup and create workflow
    pass

    # TODO 4c: Display workflow architecture
    pass

    # TODO 4d: Show configured agents
    pass

    # TODO 4e: Explain parallelization benefits
    pass


# ============================================================================
# Main Entry Point
# ============================================================================

async def main():
    """Main entry point for lesson"""
    await demo_parallel_workflow()


if __name__ == "__main__":
    asyncio.run(main())
