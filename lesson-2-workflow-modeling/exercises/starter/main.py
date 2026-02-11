"""
Event Planning Workflow System - Student Starter

Your task: Design and implement workflow patterns for an event planning system.

Focus: WORKFLOW DESIGN, not infrastructure building.
The infrastructure (workflow_modeler, state_manager, orchestrator, recovery_handler)
is complete and ready to use. You design the workflows that run on it.

Time: ~73 minutes total
TODOs: 6 focused exercises
"""

from models.event_models import (
    EventRequest, EventType, WorkflowNode, NodeType,
    VendorSelection, EventPlan
)
from workflow_modeler import WorkflowModeler
from state_manager import AdvancedStateManager
from orchestrator import MultiAgentOrchestrator, Agent
from recovery_handler import RecoveryHandler, DisruptionType
import time
import uuid


def demo_simple_sequential_workflow():
    """
    TODO 1: Design simple sequential workflow (12 minutes)

    Task: Create a workflow with these sequential steps:
      1. Gather requirements
      2. Find venue
      3. Select vendors
      4. Review and finalize

    Steps:
      - Create 4 WorkflowNode objects with NodeType.SEQUENTIAL
      - Connect them in sequence (node → next_node → next_node → None)
      - Register action functions for each node
      - Execute the workflow with a context

    Learning: Understand basic sequential workflow structure and execution

    Hints:
      - Use NodeType.SEQUENTIAL for all nodes
      - Each node's next_node_id points to the next node
      - Action functions receive context dict and return updated context
      - modeler.execute_workflow(start_node_id, context) runs the workflow
    """
    print("\n" + "="*70)
    print("TODO 1: Simple Sequential Workflow")
    print("="*70)

    modeler = WorkflowModeler()

    # TODO 1: Your code here
    # 1. Define 4 sequential nodes: gather_requirements → find_venue →
    #    select_vendors → review_plan
    # 2. Add nodes to modeler with modeler.add_nodes(nodes)
    # 3. Register action functions with modeler.register_action(name, function)
    # 4. Execute workflow with modeler.execute_workflow(start_node_id, context)

    # Example structure:
    # nodes = [
    #     WorkflowNode(
    #         node_id="gather_requirements",
    #         node_type=NodeType.SEQUENTIAL,
    #         name="Gather Requirements",
    #         description="Collect event requirements",
    #         action="gather_requirements",
    #         next_node_id="find_venue"
    #     ),
    #     # ... add 3 more nodes
    # ]

    print("\n⚠️  TODO 1: Implement sequential workflow design")
    print("Expected: 4 sequential nodes executing in order")


def demo_conditional_branching():
    """
    TODO 2: Add conditional branching (12 minutes)

    Task: Create a workflow that branches based on event type:
      - Corporate events → formal vendor selection path
      - Public events → community vendor selection path

    Steps:
      - Create a start node
      - Create a CONDITIONAL node that checks event_type
      - Create separate path nodes for corporate and public
      - Create a finalize node where both paths converge
      - Register actions and test both paths

    Learning: Understand decision points and conditional routing

    Hints:
      - Use NodeType.CONDITIONAL for decision nodes
      - Conditions dict: {"expression": "next_node_id"}
      - Example: {"event_type == 'corporate'": "corporate_path"}
      - Test with different context values to see different paths
    """
    print("\n" + "="*70)
    print("TODO 2: Conditional Branching Workflow")
    print("="*70)

    modeler = WorkflowModeler()

    # TODO 2: Your code here
    # 1. Create start node
    # 2. Create conditional decision node with conditions for corporate/public
    # 3. Create corporate_vendor_path and public_vendor_path nodes
    # 4. Create finalize node (both paths lead here)
    # 5. Register actions and test both event types

    # Example conditional node:
    # WorkflowNode(
    #     node_id="event_type_decision",
    #     node_type=NodeType.CONDITIONAL,
    #     conditions={
    #         "event_type == 'corporate'": "corporate_vendor_path",
    #         "event_type == 'public'": "public_vendor_path"
    #     },
    #     next_node_id="finalize"  # default if no condition matches
    # )

    print("\n⚠️  TODO 2: Implement conditional branching")
    print("Expected: Different execution paths for corporate vs public events")


def demo_parallel_execution():
    """
    TODO 3: Design parallel execution (12 minutes)

    Task: Execute multiple vendor selections concurrently:
      - Venue selection
      - Catering selection
      - Entertainment selection

    Steps:
      - Create a PARALLEL node that coordinates parallel execution
      - Create individual nodes for each parallel task
      - Create an aggregation node to combine results
      - Register actions and execute the workflow

    Learning: Understand parallel execution patterns for efficiency

    Hints:
      - Use NodeType.PARALLEL for parallel coordination
      - parallel_nodes parameter lists the node IDs to execute in parallel
      - Results appear in context['parallel_results']
      - Aggregation node combines parallel results into main context
    """
    print("\n" + "="*70)
    print("TODO 3: Parallel Execution Workflow")
    print("="*70)

    modeler = WorkflowModeler()

    # TODO 3: Your code here
    # 1. Create parallel coordinator node with parallel_nodes list
    # 2. Create 3 individual task nodes (venue, catering, entertainment)
    # 3. Create aggregation node to combine results
    # 4. Register actions (parallel tasks can use time.sleep to simulate work)
    # 5. Execute and observe parallel execution

    # Example parallel node:
    # WorkflowNode(
    #     node_id="parallel_vendor_selection",
    #     node_type=NodeType.PARALLEL,
    #     parallel_nodes=["select_venue", "select_catering", "select_entertainment"],
    #     next_node_id="aggregate_results"
    # )

    print("\n⚠️  TODO 3: Implement parallel execution")
    print("Expected: 3 tasks executing concurrently, then aggregated")


def demo_orchestration_and_error_handling():
    """
    TODO 4: Wire up orchestration and error handling (15 minutes)

    Task: Combine multi-agent orchestration with error handling:
      Part A - Orchestration:
        - Register multiple agents (venue, catering, entertainment, budget)
        - Create an EventRequest
        - Execute workflow through orchestrator

      Part B - Error Handling:
        - Use RecoveryHandler to handle vendor cancellation
        - Use RecoveryHandler to handle budget cuts
        - Observe recovery strategies

    Learning: Understand multi-agent coordination and resilient error handling

    Hints:
      - Agent(name, role) creates an agent
      - orchestrator.register_agent(agent) registers it
      - recovery_handler.handle_disruption(type, context, details) handles errors
      - Examine recovery results to see what strategy was applied
    """
    print("\n" + "="*70)
    print("TODO 4: Multi-Agent Orchestration + Error Handling")
    print("="*70)

    # TODO 4A: Orchestration
    # state_manager = AdvancedStateManager()
    # orchestrator = MultiAgentOrchestrator(state_manager)

    # Register agents with roles:
    # - venue_specialist
    # - catering_specialist
    # - entertainment_specialist
    # - budget_analyst

    # Create EventRequest and execute workflow

    print("\n⚠️  TODO 4A: Implement multi-agent orchestration")
    print("Expected: Multiple agents coordinated to plan event")

    # TODO 4B: Error Handling
    # recovery_handler = RecoveryHandler()

    # Test vendor cancellation:
    # context = {'event_type': 'corporate', 'budget': 15000, 'vendors': [...]}
    # result = recovery_handler.handle_disruption(
    #     DisruptionType.VENDOR_CANCELLATION,
    #     context,
    #     {'vendor_type': 'catering'}
    # )

    # Test budget cut:
    # Similar approach with DisruptionType.BUDGET_CUT

    print("\n⚠️  TODO 4B: Implement error handling")
    print("Expected: Disruptions detected and recovery strategies executed")


def demo_complete_workflows():
    """
    TODO 5: Test complete workflows (12 minutes)

    Task: Run complete end-to-end workflows for both event types:
      - Corporate event with premium vendors
      - Public event with community vendors

    Steps:
      - Set up orchestrator and agents
      - Create EventRequest for corporate event
      - Execute and create EventPlan
      - Repeat for public event
      - Compare the results

    Learning: Apply workflow patterns to real scenarios

    Hints:
      - Corporate: Higher budget, special requirements (A/V, WiFi)
      - Public: Lower budget, accessibility needs
      - Use orchestrator.create_event_plan(result) to build final plan
      - Print plan summary to see differences
    """
    print("\n" + "="*70)
    print("TODO 5: Complete Event Workflows")
    print("="*70)

    # TODO 5: Your code here
    # Setup orchestrator and agents (can reuse from TODO 4)

    # Test 1: Corporate Event
    # event_request = EventRequest(
    #     event_id="CORP-2025-001",
    #     event_type=EventType.CORPORATE,
    #     attendee_count=200,
    #     budget=35000,
    #     date="2025-08-20",
    #     special_requirements=["A/V Equipment", "WiFi"]
    # )
    # Execute and display results

    print("\n⚠️  TODO 5A: Corporate event test")
    print("Expected: Full corporate event plan with premium vendors")

    # Test 2: Public Event
    # event_request = EventRequest(
    #     event_id="PUB-2025-001",
    #     event_type=EventType.PUBLIC,
    #     attendee_count=300,
    #     budget=12000,
    #     accessibility_needs=["Wheelchair Access", "ASL Interpreter"]
    # )
    # Execute and display results

    print("\n⚠️  TODO 5B: Public event test")
    print("Expected: Full public event plan with community vendors")


def demo_performance_analysis():
    """
    TODO 6: Analyze workflow performance (10 minutes)

    Task: Track and analyze workflow performance metrics:
      - Record multiple workflow executions
      - Track success rates and execution times
      - Generate performance summaries

    Steps:
      - Use state_manager.record_execution() to log workflow runs
      - Simulate both successful and failed executions
      - Use state_manager.get_metrics_summary() to view analytics
      - Interpret the metrics

    Learning: Understand performance monitoring and optimization opportunities

    Hints:
      - record_execution(workflow_name, success, execution_time, nodes_executed)
      - Track different workflow types separately
      - Metrics include: success rate, avg time, node execution counts
      - Use this data to identify bottlenecks
    """
    print("\n" + "="*70)
    print("TODO 6: Workflow Performance Analysis")
    print("="*70)

    state_manager = AdvancedStateManager()

    # TODO 6: Your code here
    # Simulate workflow executions:
    # workflows = [
    #     ("corporate_event", True, 2.5, ["start", "venue", "catering", "finalize"]),
    #     ("corporate_event", True, 2.3, ["start", "venue", "catering", "finalize"]),
    #     ("public_event", False, 3.2, ["start", "venue", "error"]),
    #     ("public_event", True, 1.8, ["start", "venue", "vendors", "finalize"]),
    # ]

    # for workflow_name, success, exec_time, nodes in workflows:
    #     state_manager.record_execution(workflow_name, success, exec_time, nodes)

    # Get and display metrics:
    # corp_metrics = state_manager.get_metrics_summary("corporate_event")
    # pub_metrics = state_manager.get_metrics_summary("public_event")

    print("\n⚠️  TODO 6: Implement performance analysis")
    print("Expected: Metrics showing execution times, success rates, bottlenecks")


def main():
    """
    Main entry point - runs all demonstrations.

    Run this to test your implementations!
    """
    print("\n" + "="*70)
    print("EVENT PLANNING WORKFLOW SYSTEM - STUDENT VERSION")
    print("Complete TODOs 1-6 to master workflow patterns")
    print("="*70)

    demos = [
        ("Sequential Workflow", demo_simple_sequential_workflow),
        ("Conditional Branching", demo_conditional_branching),
        ("Parallel Execution", demo_parallel_execution),
        ("Orchestration + Error Handling", demo_orchestration_and_error_handling),
        ("Complete Workflows", demo_complete_workflows),
        ("Performance Analysis", demo_performance_analysis),
    ]

    for i, (name, demo_func) in enumerate(demos, 1):
        try:
            demo_func()
        except Exception as e:
            print(f"\n⚠️  Demo {i} error: {str(e)}")

    print("\n\n" + "="*70)
    print("NEXT STEPS")
    print("="*70)
    print("\n1. Complete TODOs 1-6 in order (~ 73 minutes total)")
    print("2. Test each TODO as you complete it")
    print("3. Check the solution file if you get stuck")
    print("4. Focus on WORKFLOW DESIGN, not infrastructure")
    print("\nTime Breakdown:")
    print("  TODO 1: Sequential Workflow (12 min)")
    print("  TODO 2: Conditional Branching (12 min)")
    print("  TODO 3: Parallel Execution (12 min)")
    print("  TODO 4: Orchestration + Error Handling (15 min)")
    print("  TODO 5: Complete Workflows (12 min)")
    print("  TODO 6: Performance Analysis (10 min)")
    print("\nLearning Goals:")
    print("  ✓ Design sequential workflows")
    print("  ✓ Add conditional branching")
    print("  ✓ Design parallel execution")
    print("  ✓ Handle errors gracefully")
    print("  ✓ Coordinate multiple agents")
    print("  ✓ Monitor performance")


if __name__ == "__main__":
    main()
