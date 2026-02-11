"""
Workflow Models - Design Workflow Structures

This file is for designing reusable workflow patterns.
Focus: Design thinking for workflows, not implementation.

You'll design structures that can be used across different event types.

Time: ~25 minutes total
TODOs: 2 core design exercises
"""

from typing import List, Dict, Any
from models.event_models import WorkflowNode, NodeType


class EventWorkflowDesigner:
    """
    Designs workflows for event planning.

    Students complete this to practice workflow design patterns.
    """

    @staticmethod
    def create_basic_event_workflow() -> List[WorkflowNode]:
        """
        TODO 1: Define basic event workflow structure (10 minutes)

        Task: Design a complete event planning workflow with these stages:
          1. Requirements gathering
          2. Venue selection
          3. Vendor selection (can be parallel)
          4. Budget review
          5. Finalization

        Design Considerations:
          - Should all steps be sequential or can some run in parallel?
          - Where might decisions/branching occur?
          - What happens if a step fails?

        Return: List of WorkflowNode objects forming a complete workflow

        Learning: Practice thinking about workflow structure and dependencies

        Hints:
          - Start simple with sequential flow
          - Think about dependencies (what must happen before what?)
          - Consider adding one parallel section for vendor selection
          - Use clear, descriptive node names and descriptions
        """
        # TODO 1: Your workflow design here
        # Design a workflow that includes:
        # - Sequential nodes for requirements and venue selection
        # - A parallel section for vendor selection (catering + entertainment)
        # - Sequential budget review and finalization

        # Example structure:
        # nodes = [
        #     WorkflowNode(
        #         node_id="requirements",
        #         node_type=NodeType.SEQUENTIAL,
        #         name="Gather Requirements",
        #         description="Collect all event requirements and constraints",
        #         next_node_id="venue_selection"
        #     ),
        #     WorkflowNode(
        #         node_id="venue_selection",
        #         node_type=NodeType.SEQUENTIAL,
        #         name="Select Venue",
        #         description="Choose appropriate event venue",
        #         next_node_id="parallel_vendors"
        #     ),
        #     WorkflowNode(
        #         node_id="parallel_vendors",
        #         node_type=NodeType.PARALLEL,
        #         name="Select Vendors in Parallel",
        #         description="Simultaneously select catering and entertainment",
        #         parallel_nodes=["select_catering", "select_entertainment"],
        #         next_node_id="budget_review"
        #     ),
        #     # ... add parallel task nodes and remaining workflow nodes
        # ]

        # return nodes
        raise NotImplementedError("TODO 1: Design basic event workflow structure")


    @staticmethod
    def create_vendor_selection_workflow(event_type: str) -> List[WorkflowNode]:
        """
        TODO 2: Define vendor selection workflow with branching (15 minutes)

        Task: Design a vendor selection workflow that adapts to event type:
          - Corporate events: Premium vendors, formal approval process
          - Public events: Community vendors, budget-conscious selection
          - Both paths should converge at a final validation step

        Design Considerations:
          - Use conditional branching to route by event type
          - Corporate path might need approval steps
          - Public path might prioritize cost-effectiveness
          - Both should validate selections before proceeding

        Args:
            event_type: "corporate" or "public" (used for documentation)

        Return: List of WorkflowNode objects with conditional branching

        Learning: Practice designing decision points and conditional workflows

        Hints:
          - Start with a CONDITIONAL node that checks event_type
          - Create separate paths for each event type
          - Include different vendor selection logic per path
          - Converge at a common validation/approval node
          - Consider adding error handlers for failed selections
        """
        # TODO 2: Your workflow design here
        # Design a workflow that:
        # 1. Starts with a decision node based on event_type
        # 2. Has a corporate path with premium vendor selection
        # 3. Has a public path with community vendor selection
        # 4. Both paths converge at a validation node

        # Example structure:
        # nodes = [
        #     WorkflowNode(
        #         node_id="start",
        #         node_type=NodeType.SEQUENTIAL,
        #         name="Initialize Vendor Selection",
        #         description="Prepare for vendor selection process",
        #         next_node_id="event_type_decision"
        #     ),
        #     WorkflowNode(
        #         node_id="event_type_decision",
        #         node_type=NodeType.CONDITIONAL,
        #         name="Event Type Decision Point",
        #         description="Route to appropriate vendor selection path",
        #         conditions={
        #             "event_type == 'corporate'": "corporate_vendor_path",
        #             "event_type == 'public'": "community_vendor_path"
        #         },
        #         next_node_id="validate_selections"  # default fallback
        #     ),
        #     WorkflowNode(
        #         node_id="corporate_vendor_path",
        #         node_type=NodeType.SEQUENTIAL,
        #         name="Premium Vendor Selection",
        #         description="Select high-end vendors for corporate event",
        #         action="select_premium_vendors",
        #         next_node_id="validate_selections"
        #     ),
        #     # ... add public path and validation nodes
        # ]

        # return nodes
        raise NotImplementedError("TODO 2: Design vendor selection workflow with branching")


# Demonstration of how to use workflow designs
if __name__ == "__main__":
    print("="*70)
    print("WORKFLOW MODELS - DESIGN PRACTICE")
    print("="*70)

    print("\nThis file focuses on WORKFLOW DESIGN, not execution.")
    print("Complete TODOs 1-2 to practice designing workflow structures.")

    print("\n" + "="*70)
    print("TODO Summary:")
    print("="*70)
    print("TODO 1: Basic event workflow structure (10 min)")
    print("         - Design sequential and parallel workflow")
    print("         - Consider dependencies between steps")
    print("")
    print("TODO 2: Vendor selection with branching (15 min)")
    print("         - Design conditional workflow based on event type")
    print("         - Create separate paths that converge")

    print("\n" + "="*70)
    print("Design Tips:")
    print("="*70)
    print("• Think about the WHAT and WHY, not the HOW")
    print("• Consider real-world event planning challenges")
    print("• Design for resilience and error recovery")
    print("• Keep workflows simple and understandable")
    print("• Use clear naming conventions")

    print("\n" + "="*70)
    print("Time Budget: ~25 minutes total")
    print("="*70)
