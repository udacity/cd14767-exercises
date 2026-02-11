#!/usr/bin/env python3
"""
Lesson 1: Understanding & Implementing Agentic Workflows
Task Analysis Agent - Main Entry Point

Learning Objectives:
1. Decompose complex tasks into agent-manageable steps
2. Implement basic agent coordination using ADK
3. Demonstrate workflow patterns in action

Your Focus:
- Implement the TaskAnalyzer agent (see agents/analyzer.py)
- Wire up the sequential workflow coordination
- Observe the coordinator and validator patterns (provided as reference)
"""

import os
import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from agents.analyzer import TaskAnalyzer
from agents.coordinator import WorkflowCoordinator
from agents.validator import OutputValidator
from utils.workflow import WorkflowResult, TaskRequest


def main():
    """
    Main workflow execution - demonstrates sequential agent coordination.

    TODO 1: Complete the three-agent workflow coordination
    """

    print("🎯 Lesson 1: Task Analysis Agent")
    print("=" * 50)

    # Get project ID from environment
    project_id = os.getenv('PROJECT_ID', 'your-gcp-project-id')
    print(f"📋 Project ID: {project_id}")

    # Sample complex task for analysis
    task_description = "Plan a company retreat for 50 employees including venue, catering, and team activities"

    print("\n🔧 Initializing agents...")

    # TODO 1a: Initialize the three agents
    # Hint: Each agent needs the project_id parameter
    analyzer = None  # Replace with: TaskAnalyzer(project_id)
    coordinator = None  # Replace with: WorkflowCoordinator(project_id)
    validator = None  # Replace with: OutputValidator(project_id)

    if analyzer is None:
        print("❌ TODO 1a: Initialize the three agents")
        return

    print("✅ Agents initialized successfully")

    # TODO 2: Implement the sequential workflow pattern
    print("\n🔄 Processing task through workflow...")
    print(f"📋 Task: {task_description}")

    # Create structured task request
    task_request = TaskRequest(
        description=task_description,
        complexity_level="medium",
        deadline_days=30,
        resource_constraints={}
    )

    # TODO 2a: Step 1 - Analyze the task
    # Call: analyzer.analyze_task(task_request)
    # Store result in: analysis_result
    print("\n🔍 Step 1: Analyzing task...")
    print("❌ TODO 2a: Call analyzer.analyze_task()")
    return

    # TODO 2b: Step 2 - Create coordination plan
    # Call: coordinator.create_workflow_plan(analysis_result, task_request)
    # Store result in: coordination_plan
    print("\n📋 Step 2: Creating coordination plan...")
    print("❌ TODO 2b: Call coordinator.create_workflow_plan()")
    return

    # TODO 2c: Step 3 - Validate the workflow
    # Call: validator.validate_workflow(coordination_plan)
    # Store result in: validation_result
    print("\n✅ Step 3: Validating workflow...")
    print("❌ TODO 2c: Call validator.validate_workflow()")
    return

    # TODO 3: Display the workflow results
    print("\n" + "="*60)
    print("📊 WORKFLOW ANALYSIS RESULTS")
    print("="*60)

    # TODO 3a: Display analysis summary
    # Show: number of components, total hours, complexity score
    print("\n📊 Analysis Summary:")
    print("❌ TODO 3a: Display analysis results")

    # TODO 3b: Display execution sequence
    # Show: the ordered list from coordination_plan.execution_sequence
    print("\n📋 Execution Sequence:")
    print("❌ TODO 3b: Display execution sequence")

    # TODO 3c: Display validation results
    # Show: is_valid, confidence_score, any warnings
    print("\n✅ Validation Results:")
    print("❌ TODO 3c: Display validation results")

    print("\n🎉 Workflow complete!")


def demonstrate_patterns():
    """
    Preview of workflow patterns covered in later lessons.
    No TODOs - just observe the pattern descriptions.
    """
    print("\n📚 Workflow Pattern Preview")
    print("-" * 40)

    print("🔗 Sequential Pattern (Today's lesson):")
    print("   Task → Analysis → Planning → Validation → Output")
    print("   Each step depends on the previous step's output")

    print("\n⚡ Parallel Pattern (Lesson 6):")
    print("   Task → [Multiple agents working simultaneously] → Synthesis")

    print("\n🎯 Routing Pattern (Lesson 5):")
    print("   Input → Classification → Route to Specialist → Output")

    print("\n🔄 Evaluator-Optimizer (Lesson 7):")
    print("   Execute → Evaluate → Improve → Re-execute")

    print("\n👥 Orchestrator-Workers (Lesson 8):")
    print("   Central coordinator managing multiple specialist workers")


if __name__ == "__main__":
    print("🚀 Starting Lesson 1: Agentic Workflow Analysis\n")

    # Check prerequisites
    try:
        from google.adk.agents import LlmAgent
        print("✅ ADK available")
    except ImportError:
        print("⚠️  ADK not available - will use rule-based fallback")

    try:
        from google import genai
        print("✅ Google Gen AI available")
    except ImportError:
        print("⚠️  Google Gen AI not available - will use rule-based fallback")

    print()

    # Run main workflow
    main()

    # Show pattern preview
    demonstrate_patterns()

    print("\n" + "="*50)
    print("📋 Lesson 1 Exercise Complete!")
    print("\nNext Steps:")
    print("1. Review coordinator.py - observe the dependency sequencing pattern")
    print("2. Review validator.py - observe the multi-criteria evaluation pattern")
    print("3. Test with different task descriptions")
    print("4. Prepare for Lesson 2: Advanced Workflow Modeling")
