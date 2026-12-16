"""
Lesson 6: Intelligent Parallelization with ADK Multi-Agent Systems
======================================================================

This is the complete solution with all TODOs implemented.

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
# TODO 1: Define Domain Models for Parallel Tasks - SOLUTION
# ============================================================================

@dataclass
class ParallelTask:
    """Represents a task for parallel execution."""
    task_id: str
    task_type: str  # "processing" or "validation"
    content: str
    priority: int = 1

    def __post_init__(self):
        """TODO 1b: Validate task data - SOLUTION"""
        if not self.task_id:
            raise ValueError("task_id cannot be empty")

        valid_types = ["processing", "validation"]
        if self.task_type not in valid_types:
            raise ValueError(f"task_type must be one of {valid_types}")


@dataclass
class TaskResult:
    """Represents the result of processing a task."""
    task_id: str
    success: bool
    output: str
    processing_time: float = 0.0
    error: Optional[str] = None


# ============================================================================
# TODO 2: Build Specialized Worker Agents - SOLUTION
# ============================================================================

class DataProcessorAgent(LlmAgent):
    """
    Processes data tasks.
    TODO 2a: Implement worker agent for data processing
    """

    def __init__(self, model: str = os.getenv("MODEL_NAME", "gemini-3.8-flash")):
        """TODO 2b: Initialize with system instructions - SOLUTION"""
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
        """TODO 2e: Initialize validator with instructions - SOLUTION"""
        instructions = """You are a data validation specialist.

        Validate data quality and completeness:
        - Check data completeness
        - Verify format compliance
        - Identify issues

        Provide a brief validation report.
        """

        super().__init__(
            name="validator",
            model=model,
            instruction=instructions
        )


class AggregatorAgent(LlmAgent):
    """
    Aggregates results from parallel workers.
    TODO 2g: Implement aggregator agent
    """

    def __init__(self, model: str = os.getenv("MODEL_NAME", "gemini-3.8-flash")):
        """Initialize aggregator with instructions"""
        instructions = """You are a result aggregation specialist.

        Combine and analyze results from parallel processing:
        - Summarize all processing and validation results
        - Identify patterns and trends
        - Generate summary insights

        Provide a comprehensive summary.
        """

        super().__init__(
            name="aggregator",
            model=model,
            instruction=instructions
        )


# ============================================================================
# TODO 3: Create Parallel Workflow with ADK Agents - SOLUTION
# ============================================================================

def create_parallel_workflow(project_id: str, location: str) -> SequentialAgent:
    """
    TODO 3a: Build fan-out/fan-in workflow using ParallelAgent - SOLUTION

    Architecture:
    1. Fan-out: ParallelAgent runs DataProcessor + Validator concurrently
    2. Fan-in: AggregatorAgent combines results from both
    3. SequentialAgent orchestrates: parallel → aggregation
    """

    # TODO 3b: Create specialized worker agents - SOLUTION
    # Note: Agents use Vertex AI automatically through ADK's global configuration
    genai.Client(
        vertexai=True,
        project=project_id,
        location=location
    )

    processor = DataProcessorAgent()
    validator = ValidatorAgent()
    aggregator = AggregatorAgent()

    # TODO 3c: Build ParallelAgent for concurrent execution - SOLUTION
    # This is the fan-out: both agents run simultaneously
    parallel_stage = ParallelAgent(
        name="parallel_workers",
        sub_agents=[processor, validator]
    )

    # TODO 3d: Wrap with SequentialAgent for fan-out then fan-in - SOLUTION
    # This orchestrates: run parallel workers, then aggregate results
    workflow = SequentialAgent(
        name="parallel_workflow",
        sub_agents=[parallel_stage, aggregator]
    )

    return workflow


# ============================================================================
# TODO 4: Demonstrate Parallel Pattern - SOLUTION
# ============================================================================

async def demo_parallel_workflow():
    """TODO 4a: Demonstrate parallel workflow concepts - SOLUTION"""
    print("\n" + "=" * 70)
    print("🚀 ADK Parallel Agent Workflow Demo")
    print("=" * 70)

    # Setup Vertex AI
    project_id = os.getenv('PROJECT_ID')
    location = os.getenv('LOCATION', 'global')

    if not project_id:
        print("⚠️  Error: PROJECT_ID environment variable not set")
        print("   Set it with: export PROJECT_ID='your-gcp-project-id'")
        return

    print(f"\n🔧 Vertex AI Configuration:")
    print(f"   Project: {project_id}")
    print(f"   Location: {location}\n")

    # TODO 4b: Create workflow - SOLUTION
    print("📦 Creating Parallel Workflow...")
    workflow = create_parallel_workflow(project_id, location)
    print(f"  ✅ Workflow created: {type(workflow).__name__}")
    print(f"  ✅ Sub-agents: {len(workflow.sub_agents)}")

    # TODO 4c: Demonstrate architecture - SOLUTION
    print("\n⚡ Workflow Architecture (Fan-out/Fan-in):")
    print("  Stage 1: ParallelAgent (Fan-out)")
    print("    ├─ DataProcessor runs concurrently")
    print("    └─ Validator runs concurrently")
    print("  Stage 2: Aggregator (Fan-in)")
    print("    └─ Combines results from both parallel workers\n")

    # TODO 4d: Show agent details - SOLUTION
    print("📊 Configured Agents:")
    parallel_stage = workflow.sub_agents[0]
    aggregator = workflow.sub_agents[1]

    print(f"  Parallel Stage: {parallel_stage.name}")
    for agent in parallel_stage.sub_agents:
        print(f"    ├─ {agent.name} ({type(agent).__name__})")
    print(f"  Aggregator: {aggregator.name} ({type(aggregator).__name__})")

    # TODO 4e: Explain parallelization benefits - SOLUTION
    print("\n💡 Parallelization Benefits:")
    print("  ✓ DataProcessor and Validator run concurrently (not sequentially)")
    print("  ✓ Reduced total execution time through parallel fan-out")
    print("  ✓ ADK manages execution order and coordination")
    print("  ✓ Clean orchestration with ParallelAgent + SequentialAgent")

    print("\n🔑 Key Concepts Demonstrated:")
    print("  1. ParallelAgent(name='...', sub_agents=[...]) for concurrent execution")
    print("  2. SequentialAgent wraps parallel stage + aggregator for fan-out/fan-in")
    print("  3. ADK handles all concurrency complexity automatically")
    print("  4. Production-ready pattern using ADK primitives")

    print("\n📝 In Production:")
    print("  • This workflow would be deployed to a server/runner")
    print("  • Agents would process real data through ADK's execution engine")
    print("  • The parallel pattern scales to multiple agents easily")
    print("  • State management happens automatically within ADK")

    print("\n" + "=" * 70)
    print("✅ Demo Complete!")
    print("=" * 70)
    print("\n🎓 You've learned:")
    print("  • How to create ParallelAgent for concurrent execution")
    print("  • How to use SequentialAgent for fan-out/fan-in orchestration")
    print("  • ADK's built-in primitives for parallelization")
    print("  • Production patterns for multi-agent workflows\n")


# ============================================================================
# Main Entry Point
# ============================================================================

async def main():
    """Main entry point for lesson"""
    await demo_parallel_workflow()


if __name__ == "__main__":
    asyncio.run(main())
