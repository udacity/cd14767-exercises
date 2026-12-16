#!/usr/bin/env python3
"""
Lesson 3: Implementing Agentic Workflows with ADK
Customer Support Multi-Step Agent System

Learning Objectives (from Udacity Module Dictionary):
1. Define agent classes and their components
2. Integrate LLM calls to Vertex AI Gemini
3. Utilize ADK's SequentialAgent and ParallelAgent
4. Coordinate multi-step agent execution
5. Test small multi-step agent workflows

Your Task:
Build a small multi-step agent that processes customer support tickets through
classification, resolution, and formatting steps using ADK coordination patterns.

Time Estimate: 120 minutes (5 TODOs x 20-30 min each)
"""

import os
import asyncio
from typing import Dict, Any, List
import time
import json

# TODO 1 imports will go here
# from google.adk.agents import LlmAgent
# from google import genai
# from google.genai.types import GenerateContentConfig


def setup_environment():
    """
    Setup Google Cloud and Vertex AI environment.

    Returns configuration for ADK agents.
    """
    project_id = os.getenv('PROJECT_ID', 'your-gcp-project-id')
    location = os.getenv('LOCATION', 'global')

    # ADK's runner builds its own Gemini client from these three variables; it does not read PROJECT_ID or LOCATION
    os.environ.setdefault('GOOGLE_GENAI_USE_VERTEXAI', 'TRUE')
    if os.getenv('PROJECT_ID'):  # unset: ADK uses the project of the key file
        os.environ.setdefault('GOOGLE_CLOUD_PROJECT', project_id)
    os.environ.setdefault('GOOGLE_CLOUD_LOCATION', location)

    print(f"🔧 Environment Configuration:")
    print(f"   Project: {project_id}")
    print(f"   Location: {location}")

    return {
        'project_id': project_id,
        'location': location
    }


# ==============================================================================
# TODO 1: Define ADK Agent Classes (20 minutes)
# ==============================================================================
#
# Learning Objective: "defining agent classes, their components"
#
# Task: Create two specialized agent classes using ADK's LlmAgent:
#   1. TicketClassifierAgent - classifies tickets by category and priority
#   2. TicketResolverAgent - generates resolution suggestions
#
# Key Concepts:
#   - Agent class inheritance from LlmAgent
#   - System prompts for agent behavior
#   - Agent initialization with model
#
# Instructions:
#   1. Import LlmAgent from google.adk.agents
#   2. Create TicketClassifierAgent class:
#      - Inherits from LlmAgent
#      - System prompt: classify by category (billing/technical/feature) and priority
#      - Return JSON format classification
#   3. Create TicketResolverAgent class:
#      - Inherits from LlmAgent
#      - System prompt: provide detailed resolution steps
#      - Return structured resolution guidance
#
# Example Structure:
# ```python
# class TicketClassifierAgent(LlmAgent):
#     def __init__(self, model: str):
#         instruction = "You are a customer support classifier..."
#         super().__init__(
#             name="ticket_classifier",
#             model=model,  # Model name as string
#             instruction=instruction,  # ADK uses 'instruction' not 'system_prompt'
#             generate_content_config=GenerateContentConfig(...)
#         )
# ```
#
# Hint: ADK agents use 'instruction' and 'name' parameters
# ==============================================================================

class TicketClassifierAgent:
    """
    TODO 1a: Implement ticket classification agent.

    This agent should:
    - Analyze support ticket text
    - Classify by category: billing, technical, feature_request
    - Determine priority: critical, high, medium, low
    - Return JSON format: {"category": "...", "priority": "..."}
    """
    def __init__(self, model=None):
        # TODO 1a: Inherit from LlmAgent and set system prompt
        print("⚠️  TODO 1a: Implement TicketClassifierAgent with ADK LlmAgent")
        pass

    async def run(self, ticket_text: str) -> dict:
        """Classify ticket - placeholder until TODO 1 is complete."""
        # Mock response for testing
        return {
            "category": "technical",
            "priority": "medium",
            "reasoning": "TODO 1: Replace with actual LLM classification"
        }


class TicketResolverAgent:
    """
    TODO 1b: Implement ticket resolution agent.

    This agent should:
    - Take classified ticket information
    - Generate detailed resolution steps
    - Provide specific actions and explanations
    - Return structured resolution guidance
    """
    def __init__(self, model=None):
        # TODO 1b: Inherit from LlmAgent and set system prompt
        print("⚠️  TODO 1b: Implement TicketResolverAgent with ADK LlmAgent")
        pass

    async def run(self, ticket_info: dict) -> dict:
        """Generate resolution - placeholder until TODO 1 is complete."""
        # Mock response for testing
        return {
            "resolution_steps": [
                "TODO 1: Replace with actual LLM resolution",
                "Check system logs for errors",
                "Contact support if issue persists"
            ],
            "estimated_time": "10 minutes"
        }


# ==============================================================================
# TODO 2: Integrate Vertex AI Gemini (25 minutes)
# ==============================================================================
#
# Learning Objective: "including LLM calls to Vertex AI Gemini"
#
# Task: Connect your agents to Vertex AI Gemini for LLM capabilities
#
# Key Concepts:
#   - Vertex AI client initialization
#   - Model selection (gemini-3.8-flash)
#   - Generation configuration
#   - Agent initialization with model
#
# Instructions:
#   1. Initialize Vertex AI Gemini client
#   2. Select appropriate model (gemini-3.8-flash recommended)
#   3. Configure generation parameters (temperature, max_tokens, etc.)
#   4. Initialize agents with configured model
#   5. Test LLM calls with sample tickets
#
# Example:
# ```python
# from google import genai
#
# client = genai.Client(
#     vertexai=True,
#     project=project_id,
#     location=location
# )
#
# model_name = os.getenv('MODEL_NAME', 'gemini-3.8-flash')
# classifier_agent = TicketClassifierAgent(model=model_name)
# ```
#
# Hint: Start with low temperature (0.3-0.5) for consistent classifications
# ==============================================================================

async def setup_agents_with_gemini(config: Dict[str, str]):
    """
    TODO 2: Initialize agents with Vertex AI Gemini.

    Steps:
    1. Create Vertex AI client with project and location
    2. Select model (gemini-3.8-flash)
    3. Initialize classifier and resolver agents with model
    4. Test with sample ticket

    Returns:
        Dictionary with initialized agents
    """
    print("\n" + "="*70)
    print("TODO 2: Integrate Vertex AI Gemini with Agents")
    print("="*70)

    # TODO 2a: Initialize Vertex AI Gemini client
    # from google import genai
    # client = genai.Client(vertexai=True, project=..., location=...)
    print("⚠️  TODO 2a: Initialize Vertex AI Gemini client")

    # TODO 2b: Select model name
    # model_name = os.getenv('MODEL_NAME', 'gemini-3.8-flash')
    # (Configuration is done in agent __init__, not here)
    print("⚠️  TODO 2b: Select Gemini model name")

    # TODO 2c: Initialize agents with model name
    # classifier_agent = TicketClassifierAgent(model=model_name)
    # resolver_agent = TicketResolverAgent(model=model_name)
    classifier_agent = TicketClassifierAgent()
    resolver_agent = TicketResolverAgent()
    print("⚠️  TODO 2c: Initialize agents with Gemini model name")

    # Note: Individual agent testing with ADK runners is complex.
    # For this lesson, focus on understanding the patterns.
    # Agents will work when composed in workflows (TODO 3-5).
    print("\n✅ Agents initialized and ready for workflow coordination!")
    print("   (Agents will be tested via workflow patterns in TODO 3-5)")

    return {
        'classifier': classifier_agent,
        'resolver': resolver_agent
    }


# ==============================================================================
# TODO 3: Use SequentialAgent & ParallelAgent (30 minutes)
# ==============================================================================
#
# Learning Objective: "Utilize ADK's SequentialAgent, ParallelAgent"
#
# Task: Learn ADK's coordination patterns (conceptual demonstration)
#
# Key Concepts:
#   - SequentialAgent: Execute agents in order (step 1 → step 2 → step 3)
#   - ParallelAgent: Execute agents concurrently (all at once)
#   - Hybrid patterns: Combine sequential and parallel
#   - Data flow between agents
#
# Instructions:
#   For this TODO, focus on understanding the patterns conceptually.
#   Print examples showing:
#   1. Sequential pattern: When and how to use
#   2. Parallel pattern: When and how to use
#   3. Hybrid pattern: Combining both
#   4. Key insight: Agents can only have one parent
#
# Example Output:
# ```
# Sequential Pattern:
#   SequentialAgent(name='workflow', sub_agents=[agent1, agent2, agent3])
#   → Executes agents in order: agent1 → agent2 → agent3
#   → Each agent receives the previous agent's output
#   → Use when: Steps depend on each other
#
# Parallel Pattern:
#   ParallelAgent(name='workflow', sub_agents=[agent1, agent2, agent3])
#   → Executes agents concurrently
#   → Use when: Tasks are independent
# ```
#
# Hint: Print clear explanations of each pattern with examples
# ==============================================================================

async def build_coordination_workflows(agents: Dict[str, Any]):
    """
    TODO 3: Build workflows using SequentialAgent and ParallelAgent.

    Create three workflow patterns:
    1. Sequential: classify → resolve → format (steps depend on each other)
    2. Parallel: multiple analyses at once (independent tasks)
    3. Hybrid: parallel analysis → sequential processing

    Args:
        agents: Dictionary of initialized agents
    """
    print("\n" + "="*70)
    print("TODO 3: Use SequentialAgent & ParallelAgent Coordination")
    print("="*70)

    # TODO 3: Demonstrate coordination patterns conceptually
    # Focus on explaining the patterns rather than creating actual workflows

    # TODO 3a: Print Sequential Pattern explanation
    print("⚠️  TODO 3a: Explain Sequential Pattern")
    # print("✅ Sequential Pattern:")
    # print("   SequentialAgent(name='workflow', sub_agents=[agent1, agent2, agent3])")
    # print("   → Executes agents in order: agent1 → agent2 → agent3")
    # print("   → Use when: Steps depend on each other")

    # TODO 3b: Print Parallel Pattern explanation
    print("⚠️  TODO 3b: Explain Parallel Pattern")
    # print("\n✅ Parallel Pattern:")
    # print("   ParallelAgent(name='workflow', sub_agents=[agent1, agent2, agent3])")
    # print("   → Executes agents concurrently")
    # print("   → Use when: Tasks are independent")

    # TODO 3c: Print Hybrid Pattern explanation
    print("⚠️  TODO 3c: Explain Hybrid Pattern")
    # print("\n✅ Hybrid Pattern:")
    # print("   SequentialAgent(name='hybrid', sub_agents=[ParallelAgent(...), agent3, agent4])")
    # print("   → Combines both patterns for complex workflows")

    # TODO 3d: Print key insight
    print("⚠️  TODO 3d: Explain key insight about agent parents")
    # print("\n💡 Key Insight:")
    # print("   Agents can only have one parent, so plan your workflow hierarchy carefully.")

    return {
        'sequential_pattern': 'SequentialAgent',
        'parallel_pattern': 'ParallelAgent',
        'hybrid_pattern': 'SequentialAgent + ParallelAgent'
    }


# ==============================================================================
# TODO 4: Coordinate Multi-Step Execution (25 minutes)
# ==============================================================================
#
# Learning Objective: "coordinating their execution for a small multi-step agent"
#
# Task: Demonstrate multi-step workflow structure (conceptual)
#
# Key Concepts:
#   - Multi-step workflow coordination
#   - Data passing between steps
#   - Conditional routing based on classification
#   - Workflow orchestration patterns
#
# Instructions:
#   For this TODO, print a clear explanation showing:
#   1. Multi-step workflow structure (class with process method)
#   2. The 5 steps: classify → route → resolve → format → return
#   3. How data flows between steps
#   4. Example of how a ticket flows through the system
#
# Focus on the pattern, not the implementation details
#
# Example:
# ```python
# class SupportWorkflow:
#     async def process(self, ticket_text: str) -> dict:
#         # Step 1: Classify
#         classification = await run_agent(self.classifier, ticket_text)
#
#         # Step 2: Route based on category
#         resolver = self.resolvers[classification['category']]
#
#         # Step 3: Resolve
#         resolution = await run_agent(resolver, ...)
#
#         return result
# ```
#
# Hint: Think of this as a pipeline where each step adds to the result
# ==============================================================================

class SupportWorkflow:
    """
    TODO 4: Implement coordinated multi-step support workflow.

    This workflow should:
    1. Classify incoming ticket (category + priority)
    2. Route to appropriate specialized resolver
    3. Generate resolution based on ticket type
    4. Format final response

    Demonstrates: Small multi-step agent with coordination
    """

    def __init__(self, classifier, resolvers: dict):
        """
        Initialize workflow with classifier and specialized resolvers.

        Args:
            classifier: Agent to classify tickets
            resolvers: Dict mapping categories to resolver agents
                      e.g., {'billing': billing_agent, 'technical': tech_agent}
        """
        self.classifier = classifier
        self.resolvers = resolvers
        print("⚠️  TODO 4: Implement multi-step workflow coordination")

    async def process(self, ticket_text: str) -> dict:
        """
        TODO 4: Execute multi-step workflow with data passing.

        Steps:
        1. Classify ticket → get category and priority
        2. Route to appropriate resolver based on category
        3. Generate resolution with context from classification
        4. Format and return complete result

        Args:
            ticket_text: Raw ticket description

        Returns:
            Complete workflow result with classification and resolution
        """
        # TODO 4a: Step 1 - Classify ticket
        # (run_agent() is the helper in ../solution/main.py)
        # classification = await run_agent(self.classifier, ticket_text)
        # category = classification['category']
        # priority = classification['priority']

        # TODO 4b: Step 2 - Route to specialized resolver
        # resolver = self.resolvers.get(category, self.resolvers['technical'])

        # TODO 4c: Step 3 - Generate resolution with context
        # resolution = await run_agent(
        #     resolver,
        #     f"Ticket: {ticket_text}\nPriority: {priority}\nCategory: {category}"
        # )

        # TODO 4d: Step 4 - Format complete result
        # return {
        #     'ticket': ticket_text,
        #     'classification': classification,
        #     'resolution': resolution,
        #     'timestamp': time.time()
        # }

        # Placeholder until TODO 4 is complete
        return {
            'ticket': ticket_text,
            'status': 'TODO 4: Implement multi-step coordination',
            'classification': {'category': 'unknown', 'priority': 'medium'},
            'resolution': {'steps': ['Implement TODO 4']}
        }


async def demonstrate_multi_step_workflow(agents: Dict[str, Any]):
    """
    TODO 4: Demonstrate multi-step workflow structure (conceptual).

    Show how to coordinate multiple agents in a workflow.
    """
    print("\n" + "="*70)
    print("TODO 4: Coordinate Multi-Step Agent Execution")
    print("="*70)

    # TODO 4: Print multi-step workflow structure explanation
    print("⚠️  TODO 4: Demonstrate multi-step workflow pattern")

    # Uncomment and complete:
    # print("\n📋 Multi-Step Workflow Structure:")
    # print("   class SupportWorkflow:")
    # print("       def __init__(self, classifier, resolvers, formatter):")
    # print("           # Store agents for coordination")
    # print("")
    # print("       async def process(self, ticket_text: str) -> dict:")
    # print("           # Step 1: Classify ticket")
    # print("           classification = await run_agent(self.classifier, ticket_text)")
    # print("           category = classification['category']")
    # print("")
    # print("           # Step 2: Route to specialized resolver")
    # print("           resolver = self.resolvers[category]")
    # print("")
    # print("           # Step 3: Generate resolution")
    # print("           resolution = await run_agent(resolver, ticket_with_context)")
    # print("")
    # print("           # Step 4: Format response")
    # print("           response = await run_agent(self.formatter, full_context)")
    # print("")
    # print("           # Step 5: Return complete result")
    # print("           return {classification, resolution, response, metadata}")
    #
    # print("\n📝 Example Flow:")
    # print("   Input: 'Payment failed with error 500'")
    # print("   → Step 1: Classifier → {category: 'billing', priority: 'critical'}")
    # print("   → Step 2: Route → billing_resolver selected")
    # print("   → Step 3: Resolver → {steps: ['Check gateway', ...]}")
    # print("   → Step 4: Formatter → {subject: '...', message: '...'}")
    # print("   → Output: Complete customer support response")

    return None  # Conceptual demo


# ==============================================================================
# TODO 5: Test Small Multi-Step Agent (20 minutes)
# ==============================================================================
#
# Learning Objective: Test and validate "small multi-step agent" functionality
#
# Task: Demonstrate testing strategy (conceptual)
#
# Key Concepts:
#   - Test scenario design
#   - Coverage (categories, priorities, edge cases)
#   - Metrics to track
#   - What good testing achieves
#
# Instructions:
#   For this TODO, print a clear explanation showing:
#   1. Testing strategy (4 steps: define, execute, validate, calculate)
#   2. Example test scenarios covering all cases
#   3. Key metrics to track (success rate, accuracy, time)
#   4. What good testing achieves for production readiness
#
# Focus on the testing approach, not actual implementation
#
# Example:
# ```python
# test_scenarios = [
#     {
#         'name': 'Critical billing issue',
#         'ticket': 'Payment failed...',
#         'expected_category': 'billing',
#         'expected_priority': 'critical'
#     }
# ]
#
# for scenario in test_scenarios:
#     result = await workflow.process(scenario['ticket'])
#     success = validate(result, scenario)
# ```
#
# Hint: Good tests cover happy path, edge cases, and error scenarios
# ==============================================================================

async def test_multi_step_agent(workflow):
    """
    TODO 5: Demonstrate testing strategy (conceptual).

    Show how to test and validate multi-step agent workflows.
    """
    print("\n" + "="*70)
    print("TODO 5: Test Small Multi-Step Agent Workflow")
    print("="*70)

    # TODO 5: Print testing strategy explanation
    print("⚠️  TODO 5: Demonstrate testing strategy and metrics")

    # Uncomment and complete:
    # print("\n📋 Testing Strategy:")
    # print("   1. Define Test Scenarios")
    # print("      - Cover all categories: billing, technical, feature_request")
    # print("      - Cover all priorities: critical, high, medium, low")
    # print("      - Include edge cases: ambiguous tickets, multiple issues")
    # print("")
    # print("   2. Execute Tests")
    # print("      for scenario in test_scenarios:")
    # print("          result = await workflow.process(scenario['ticket'])")
    # print("          execution_time = measure_time()")
    # print("")
    # print("   3. Validate Results")
    # print("      correct_category = (result['category'] == expected_category)")
    # print("      success = correct_category and correct_priority")
    # print("")
    # print("   4. Calculate Metrics")
    # print("      - Success Rate: % of tests passed")
    # print("      - Category Accuracy: % correct classifications")
    # print("      - Average Execution Time: mean time per ticket")
    #
    # print("\n📊 Example Test Scenarios:")
    # scenarios = [
    #     "Critical billing: 'Payment processing broken, affecting 100+ customers'",
    #     "High technical: 'Application crashes on startup after update'",
    #     "Medium feature: 'Add bulk export feature for reports'",
    #     "Low feature: 'Would be nice to have dark mode option'",
    #     "Edge case: 'Something is wrong with my account' (ambiguous)",
    # ]
    # for i, scenario in enumerate(scenarios, 1):
    #     print(f"   {i}. {scenario}")
    #
    # print("\n💡 Key Metrics to Track:")
    # print("   ✅ Success Rate: ≥80% is excellent")
    # print("   ✅ Execution Time: <5s per ticket is efficient")
    # print("   ✅ Edge Case Handling: Workflow completes without errors")

    return {
        'conceptual': True,
        'test_count': 6,
        'categories_covered': ['billing', 'technical', 'feature_request'],
        'priorities_covered': ['critical', 'high', 'medium', 'low']
    }


# ==============================================================================
# Main Execution
# ==============================================================================

async def main():
    """
    Main execution function - runs all TODOs in sequence.

    This demonstrates the complete learning progression:
    1. Define ADK agent classes
    2. Integrate Vertex AI Gemini
    3. Use SequentialAgent & ParallelAgent
    4. Coordinate multi-step execution
    5. Test small multi-step agent
    """
    print("\n" + "="*70)
    print("🎓 Lesson 3: Implementing Agentic Workflows with ADK")
    print("="*70)
    print("\nLearning Objectives:")
    print("  1. Define agent classes and components")
    print("  2. Integrate LLM calls to Vertex AI Gemini")
    print("  3. Utilize SequentialAgent and ParallelAgent")
    print("  4. Coordinate multi-step agent execution")
    print("  5. Test small multi-step agent workflows")
    print("="*70)

    # Setup environment
    config = setup_environment()

    # TODO 2: Setup agents with Gemini (builds on TODO 1)
    agents = await setup_agents_with_gemini(config)

    # TODO 3: Build coordination workflows (uses agents from TODO 2)
    workflows = await build_coordination_workflows(agents)

    # TODO 4: Create and test multi-step workflow
    workflow = await demonstrate_multi_step_workflow(agents)

    # TODO 5: Comprehensive testing
    test_results = await test_multi_step_agent(workflow)

    # Summary
    print("\n" + "="*70)
    print("🎉 Lesson 3 Complete!")
    print("="*70)
    print("\n✅ What You've Learned:")
    print("   • How to define ADK agent classes with specialized behaviors")
    print("   • How to integrate Vertex AI Gemini with your agents")
    print("   • How to use SequentialAgent and ParallelAgent for coordination")
    print("   • How to build multi-step agent workflows with data passing")
    print("   • How to test and validate agent performance")

    print("\n🚀 Next Steps:")
    print("   • Experiment with different agent configurations")
    print("   • Try creating custom agent types for specific tasks")
    print("   • Optimize prompts based on test results")
    print("   • Apply these patterns to your capstone project")

    print("\n📚 Resources:")
    print("   • ADK Documentation: https://adk.dev/")
    print("   • Vertex AI Gemini: https://cloud.google.com/vertex-ai/docs/generative-ai/model-reference/gemini")
    print("   • Solution Code: ../solution/main.py")


if __name__ == "__main__":
    print("🚀 Starting Lesson 3: ADK Workflow Implementation")

    # Check if ADK is available
    try:
        from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
        print("✅ Google ADK available - ready to implement!")
    except ImportError:
        print("⚠️  Google ADK not installed")
        print("   Install: pip install google-adk")
        print("   Continue with mock implementations for learning")

    # Check if Vertex AI is available
    try:
        from google import genai
        print("✅ Vertex AI Gemini available - ready for LLM calls!")
    except ImportError:
        print("⚠️  Vertex AI Gemini SDK not installed")
        print("   Install: pip install google-genai")
        print("   Continue with mock implementations for learning")

    print("\n" + "="*70)

    # Run main workflow
    asyncio.run(main())
