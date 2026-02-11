"""
Workflow Models - Design Workflow Structures (SOLUTION)

This file contains completed solutions for the 2 workflow design TODOs.
Focus: Design thinking for workflows, not implementation.

Time: ~25 minutes for students to complete
"""

from typing import List, Dict, Any
from models.event_models import WorkflowNode, NodeType


class EventWorkflowDesigner:
    """
    Designs workflows for event planning.

    Complete solution with both TODOs implemented.
    """

    @staticmethod
    def create_basic_event_workflow() -> List[WorkflowNode]:
        """
        TODO 1 (COMPLETE): Define basic event workflow structure

        This workflow includes:
        - Sequential nodes for requirements and venue selection
        - A parallel section for vendor selection (catering + entertainment)
        - Sequential budget review and finalization
        """
        nodes = [
            # Stage 1: Requirements gathering (sequential)
            WorkflowNode(
                node_id="requirements",
                node_type=NodeType.SEQUENTIAL,
                name="Gather Requirements",
                description="Collect all event requirements and constraints",
                action="gather_requirements",
                next_node_id="venue_selection"
            ),

            # Stage 2: Venue selection (sequential)
            WorkflowNode(
                node_id="venue_selection",
                node_type=NodeType.SEQUENTIAL,
                name="Select Venue",
                description="Choose appropriate event venue based on requirements",
                action="select_venue",
                next_node_id="parallel_vendors"
            ),

            # Stage 3: Parallel vendor selection
            WorkflowNode(
                node_id="parallel_vendors",
                node_type=NodeType.PARALLEL,
                name="Select Vendors in Parallel",
                description="Simultaneously select catering and entertainment vendors",
                parallel_nodes=["select_catering", "select_entertainment"],
                next_node_id="budget_review"
            ),

            # Parallel task: Catering selection
            WorkflowNode(
                node_id="select_catering",
                node_type=NodeType.SEQUENTIAL,
                name="Select Catering",
                description="Choose catering vendor based on budget and preferences",
                action="select_catering",
                next_node_id=None  # Parallel tasks don't chain
            ),

            # Parallel task: Entertainment selection
            WorkflowNode(
                node_id="select_entertainment",
                node_type=NodeType.SEQUENTIAL,
                name="Select Entertainment",
                description="Choose entertainment based on event type",
                action="select_entertainment",
                next_node_id=None  # Parallel tasks don't chain
            ),

            # Stage 4: Budget review (sequential)
            WorkflowNode(
                node_id="budget_review",
                node_type=NodeType.SEQUENTIAL,
                name="Review Budget",
                description="Review total costs and ensure within budget",
                action="review_budget",
                next_node_id="finalization"
            ),

            # Stage 5: Finalization (sequential)
            WorkflowNode(
                node_id="finalization",
                node_type=NodeType.SEQUENTIAL,
                name="Finalize Event Plan",
                description="Complete and approve the final event plan",
                action="finalize_plan",
                next_node_id=None  # End of workflow
            )
        ]

        return nodes

    @staticmethod
    def create_vendor_selection_workflow(event_type: str) -> List[WorkflowNode]:
        """
        TODO 2 (COMPLETE): Define vendor selection workflow with branching

        This workflow adapts to event type:
        - Corporate events: Premium vendors, formal approval process
        - Public events: Community vendors, budget-conscious selection
        - Both paths converge at a final validation step
        """
        nodes = [
            # Start: Initialize vendor selection
            WorkflowNode(
                node_id="start",
                node_type=NodeType.SEQUENTIAL,
                name="Initialize Vendor Selection",
                description="Prepare for vendor selection process",
                action="initialize_vendors",
                next_node_id="event_type_decision"
            ),

            # Decision point: Route based on event type
            WorkflowNode(
                node_id="event_type_decision",
                node_type=NodeType.CONDITIONAL,
                name="Event Type Decision Point",
                description="Route to appropriate vendor selection path",
                conditions={
                    "event_type == 'corporate'": "corporate_vendor_path",
                    "event_type == 'public'": "community_vendor_path"
                },
                next_node_id="validate_selections"  # Default fallback
            ),

            # Corporate path: Premium vendor selection
            WorkflowNode(
                node_id="corporate_vendor_path",
                node_type=NodeType.SEQUENTIAL,
                name="Premium Vendor Selection",
                description="Select high-end vendors for corporate event",
                action="select_premium_vendors",
                next_node_id="corporate_approval"
            ),

            # Corporate path: Formal approval step
            WorkflowNode(
                node_id="corporate_approval",
                node_type=NodeType.SEQUENTIAL,
                name="Corporate Approval",
                description="Get formal approval from stakeholders",
                action="get_corporate_approval",
                next_node_id="validate_selections"
            ),

            # Public path: Community vendor selection
            WorkflowNode(
                node_id="community_vendor_path",
                node_type=NodeType.SEQUENTIAL,
                name="Community Vendor Selection",
                description="Select budget-friendly community vendors",
                action="select_community_vendors",
                next_node_id="budget_check"
            ),

            # Public path: Budget verification
            WorkflowNode(
                node_id="budget_check",
                node_type=NodeType.SEQUENTIAL,
                name="Budget Verification",
                description="Verify selections are within public budget",
                action="verify_budget",
                next_node_id="validate_selections"
            ),

            # Convergence: Both paths validate here
            WorkflowNode(
                node_id="validate_selections",
                node_type=NodeType.SEQUENTIAL,
                name="Validate Selections",
                description="Final validation of all vendor selections",
                action="validate_vendors",
                next_node_id="complete",
                error_handler_id="selection_error"
            ),

            # Success: Complete vendor selection
            WorkflowNode(
                node_id="complete",
                node_type=NodeType.SEQUENTIAL,
                name="Complete Vendor Selection",
                description="Finalize and confirm vendor contracts",
                action="complete_selection",
                next_node_id=None  # End of workflow
            ),

            # Error handler: Handle selection failures
            WorkflowNode(
                node_id="selection_error",
                node_type=NodeType.ERROR_HANDLER,
                name="Handle Selection Error",
                description="Handle vendor selection failures",
                action="handle_error",
                next_node_id="event_type_decision"  # Retry from decision
            )
        ]

        return nodes


# Demonstration of workflow designs
if __name__ == "__main__":
    print("=" * 70)
    print("WORKFLOW MODELS - SOLUTION")
    print("=" * 70)

    designer = EventWorkflowDesigner()

    # Demo TODO 1: Basic event workflow
    print("\n" + "-" * 50)
    print("TODO 1: Basic Event Workflow Structure")
    print("-" * 50)

    basic_workflow = designer.create_basic_event_workflow()
    print(f"\nWorkflow has {len(basic_workflow)} nodes:")
    for node in basic_workflow:
        node_info = f"  [{node.node_type.value}] {node.node_id}"
        if node.next_node_id:
            node_info += f" -> {node.next_node_id}"
        if node.parallel_nodes:
            node_info += f" (parallel: {node.parallel_nodes})"
        print(node_info)

    # Demo TODO 2: Vendor selection workflow
    print("\n" + "-" * 50)
    print("TODO 2: Vendor Selection Workflow with Branching")
    print("-" * 50)

    vendor_workflow = designer.create_vendor_selection_workflow("corporate")
    print(f"\nWorkflow has {len(vendor_workflow)} nodes:")
    for node in vendor_workflow:
        node_info = f"  [{node.node_type.value}] {node.node_id}"
        if node.next_node_id:
            node_info += f" -> {node.next_node_id}"
        if node.conditions:
            node_info += f" (conditions: {list(node.conditions.keys())})"
        print(node_info)

    print("\n" + "=" * 70)
    print("DESIGN NOTES")
    print("=" * 70)
    print("\nTODO 1 - Basic Workflow:")
    print("  - Sequential start (requirements -> venue)")
    print("  - Parallel middle (catering + entertainment)")
    print("  - Sequential end (budget review -> finalization)")

    print("\nTODO 2 - Conditional Workflow:")
    print("  - Decision node routes by event_type")
    print("  - Corporate path: premium vendors + approval")
    print("  - Public path: community vendors + budget check")
    print("  - Both paths converge at validation")
    print("  - Error handler allows retry")

    print("\n" + "=" * 70)
    print("Time spent: ~25 minutes")
    print("=" * 70)
