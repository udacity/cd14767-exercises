"""
Lesson 4: Iterative Refinement with ADK LoopAgent
==================================================

Learning Objective:
Apply iterative refinement workflows using ADK's LoopAgent,
implementing quality-based termination and state management
for progressive improvement.

This lesson demonstrates:
1. Defining agents for iterative loops (generator + critic)
2. Building LoopAgent with termination conditions
3. Implementing quality-based early termination
4. Managing state across loop iterations
5. Complete iterative refinement workflows

Time: ~80 minutes (5 TODOs × 15-20 min each)
Recording: 8 minutes (conceptual overview + key patterns)

NOTE: LoopAgent is experimental - marked with @experimental decorator
"""

import os
from dataclasses import dataclass
from typing import Optional, Dict, Any, List
from enum import Enum

# ADK Imports
from google.adk.agents import LlmAgent, LoopAgent
from google.genai.types import GenerateContentConfig


# ============================================================================
# Domain Models - Research Refinement Workflow
# ============================================================================

class QualityLevel(str, Enum):
    """Quality assessment levels"""
    EXCELLENT = "excellent"
    GOOD = "good"
    NEEDS_IMPROVEMENT = "needs_improvement"
    POOR = "poor"


@dataclass
class ResearchQuestion:
    """Research question for iterative answering"""
    question: str
    context: Optional[str] = None
    min_quality: QualityLevel = QualityLevel.GOOD
    max_iterations: int = 3

    def to_prompt(self) -> str:
        prompt = f"Question: {self.question}"
        if self.context:
            prompt += f"\nContext: {self.context}"
        return prompt


@dataclass
class IterationResult:
    """Result from one iteration of the loop"""
    iteration: int
    answer: str
    quality: QualityLevel
    feedback: str
    should_continue: bool


# ============================================================================
# TODO 1: Define Agents for Iterative Loop (~15 min)
# ============================================================================
# Goal: Create two agents that work in a loop - generator and critic
# Pattern: Generator creates/improves output, Critic validates and provides feedback
# Key: Critic determines whether to continue (escalate=False) or stop (escalate=True)
#
# INSTRUCTIONS:
# 1. Complete ResearcherAgent - generates and refines answers
# 2. Complete CriticAgent - evaluates quality and provides feedback
# 3. Researcher should improve based on feedback from previous iterations
# 4. Critic should return should_stop=true when quality is met
#
# HINT: Critic's should_stop field maps to escalate flag that controls loop
# ============================================================================

class ResearcherAgent(LlmAgent):
    """
    Generator agent: Answers research questions or refines based on feedback.

    This agent generates initial answers and improves them based on critic feedback.
    It receives feedback from previous iterations through conversation history.
    """
    def __init__(self, model: str):
        # TODO 1.1: Define instruction for research answer generation/refinement
        # Should: Generate answers, improve based on feedback, be comprehensive
        # Output: JSON with answer, key_points, confidence, iteration_notes
        instruction = """TODO: Your instruction here

        This agent should:
        1. Answer the research question thoroughly
        2. If you receive feedback, improve your previous answer
        3. Show what you improved in each iteration

        Output JSON format:
        {
          "answer": "...",
          "key_points": [...],
          "confidence": "high/medium/low",
          "iteration_notes": "..."
        }
        """

        super().__init__(
            name="researcher",
            model=model,
            instruction=instruction,
            generate_content_config=GenerateContentConfig(
                temperature=0.7,
                max_output_tokens=8192,
                response_mime_type="application/json"
            )
        )


class CriticAgent(LlmAgent):
    """
    Validator agent: Evaluates answer quality and provides feedback.

    This agent assesses if the answer is good enough (should_stop=true)
    or needs improvement (should_stop=false to continue loop).
    """
    def __init__(self, model: str):
        # TODO 1.2: Define instruction for quality evaluation
        # Should: Evaluate quality, provide feedback, decide when to stop
        # Output: JSON with quality, feedback, should_stop
        # CRITICAL: should_stop=true maps to escalate=True (stops loop)
        instruction = """TODO: Your instruction here

        This agent should:
        1. Evaluate answer quality (excellent/good/needs_improvement/poor)
        2. Provide specific feedback for improvement
        3. Set should_stop=true if quality is good enough
        4. Set should_stop=false if more iterations needed

        Quality criteria:
        - Excellent/Good: Stop the loop (should_stop=true)
        - Needs Improvement/Poor: Continue loop (should_stop=false)

        Output JSON format:
        {
          "quality": "excellent/good/needs_improvement/poor",
          "feedback": "...",
          "should_stop": true/false,
          "reasoning": "..."
        }
        """

        super().__init__(
            name="critic",
            model=model,
            instruction=instruction,
            generate_content_config=GenerateContentConfig(
                temperature=0.3,
                max_output_tokens=8192,
                response_mime_type="application/json"
            )
        )


# ============================================================================
# TODO 2: Build LoopAgent with Termination Conditions (~20 min)
# ============================================================================
# Goal: Create LoopAgent that loops until quality met or max iterations reached
# Pattern: LoopAgent(name="research_refinement_loop", sub_agents=[researcher, critic], max_iterations=N)
# Key: Loop terminates when critic returns escalate=True OR max_iterations hit
#
# INSTRUCTIONS:
# 1. Create instances of ResearcherAgent and CriticAgent
# 2. Create LoopAgent with both agents as sub_agents
# 3. Set max_iterations as safety limit
# 4. Understand that LoopAgent runs sub_agents repeatedly
#
# HINT: The order in sub_agents matters - researcher first, then critic
# ============================================================================

def create_refinement_loop(model_name: str = os.getenv("MODEL_NAME", "gemini-3.8-flash"),
                          max_iterations: int = 3) -> LoopAgent:
    """
    Creates a LoopAgent for iterative research answer refinement.

    Flow:
    1. ResearcherAgent generates/improves answer
    2. CriticAgent evaluates quality
    3. If quality met → CriticAgent escalates (loop stops)
    4. If quality not met → Loop continues to next iteration
    5. Max iterations provides safety limit

    Args:
        model_name: Gemini model to use
        max_iterations: Maximum loop iterations (safety limit)

    Returns:
        LoopAgent configured for research refinement
    """
    # TODO 2.1: Create the two agents that will loop
    # researcher = ResearcherAgent(model=model_name)
    # critic = ...

    # TODO 2.2: Create LoopAgent with both agents
    # The loop will run: researcher → critic → researcher → critic → ...
    # Until: critic escalates OR max_iterations reached
    # refinement_loop = LoopAgent(
    #     name="research_refinement_loop",
    #     description="...",
    #     sub_agents=[...],  # Order matters!
    #     max_iterations=max_iterations
    # )

    # TODO 2.3: Return the configured loop
    # return refinement_loop

    # REMOVE THIS PLACEHOLDER when you implement above
    print("TODO 2: Implement create_refinement_loop()")
    return None


# ============================================================================
# TODO 3: Implement Quality-Based Termination (~15 min)
# ============================================================================
# Goal: Understand how critic agent triggers loop termination
# Pattern: Return Event with escalate=True to stop loop early
# Key: Critic evaluates quality and decides whether to continue or stop
#
# INSTRUCTIONS:
# 1. Review the demonstrate_termination_logic function
# 2. Understand the two termination conditions
# 3. See how escalate flag controls loop continuation
# 4. Learn when to use quality-based vs max_iterations termination
#
# HINT: This is conceptual - run it to see termination scenarios
# ============================================================================

def demonstrate_termination_logic():
    """
    Demonstrates how LoopAgent termination works.

    Two termination conditions:
    1. Explicit termination: Critic returns escalate=True when quality met
    2. Implicit termination: max_iterations reached (safety limit)

    The critic's should_stop field would map to escalate flag in practice.
    """
    print("\n" + "="*70)
    print("CONCEPTUAL: LoopAgent Termination Logic")
    print("="*70)

    print("\n📊 How LoopAgent Decides to Stop:")
    print("─" * 70)

    # TODO 3.1: Review these termination scenarios
    scenarios = [
        {
            "iteration": 1,
            "quality": "excellent",
            "should_stop": True,
            "reason": "Quality threshold met on first try",
            "action": "Critic escalates → Loop stops"
        },
        {
            "iteration": 2,
            "quality": "needs_improvement",
            "should_stop": False,
            "reason": "Quality not met, more iterations available",
            "action": "Critic continues → Loop continues to iteration 3"
        },
        {
            "iteration": 3,
            "quality": "good",
            "should_stop": True,
            "reason": "Quality threshold met after refinement",
            "action": "Critic escalates → Loop stops"
        },
        {
            "iteration": 3,
            "quality": "needs_improvement",
            "should_stop": False,
            "reason": "Max iterations reached (safety limit)",
            "action": "LoopAgent stops → Returns best attempt"
        }
    ]

    for scenario in scenarios:
        print(f"\n🔄 Iteration {scenario['iteration']}:")
        print(f"   Quality: {scenario['quality']}")
        print(f"   Should Stop: {scenario['should_stop']}")
        print(f"   Reason: {scenario['reason']}")
        print(f"   Action: {scenario['action']}")

    print("\n" + "─"*70)

    # TODO 3.2: Review these key insights about termination
    print("\n💡 Key Insights:")
    print("   • Critic agent controls loop continuation via escalate flag")
    print("   • escalate=True → Loop stops immediately")
    print("   • escalate=False → Loop continues to next iteration")
    print("   • max_iterations provides safety limit")
    print("   • Loop always terminates (quality met OR max iterations)")

    # TODO 3.3: Review the implementation pattern
    print("\n📝 Implementation Pattern:")
    print("   • Critic evaluates quality against threshold")
    print("   • If quality >= threshold: return escalate=True")
    print("   • If quality < threshold AND iterations left: return escalate=False")
    print("   • LoopAgent automatically handles the rest")

    print("\n" + "="*70 + "\n")


# ============================================================================
# TODO 4: State Management Across Iterations (~15 min)
# ============================================================================
# Goal: Understand how state/context persists across loop iterations
# Pattern: InvocationContext carries state, conversation history accumulates
# Key: Each iteration has access to all previous iterations' outputs
#
# INSTRUCTIONS:
# 1. Review the demonstrate_state_management function
# 2. Understand how conversation history accumulates
# 3. See how researcher receives feedback from previous iterations
# 4. Compare to SequentialAgent from Lesson 3
#
# HINT: Run this to visualize context flow across iterations
# ============================================================================

def demonstrate_state_management():
    """
    Demonstrates how state and context flow through LoopAgent iterations.

    Key concepts:
    1. InvocationContext persists across all iterations
    2. Conversation history accumulates (researcher output + critic feedback)
    3. Researcher sees all previous feedback in context
    4. State can include counters, flags, accumulated data
    """
    print("\n" + "="*70)
    print("CONCEPTUAL: State Management in LoopAgent")
    print("="*70)

    print("\n📊 Context Flow Across Iterations:")
    print("─" * 70)

    # TODO 4.1: Review how context flows across iterations
    iterations = [
        {
            "iteration": 1,
            "researcher_sees": "Original question only",
            "researcher_outputs": "Initial answer (attempt 1)",
            "critic_sees": "Question + Initial answer",
            "critic_outputs": "Quality: needs_improvement, Feedback: 'Add more evidence'",
            "context_accumulated": ["Question", "Answer v1", "Feedback v1"]
        },
        {
            "iteration": 2,
            "researcher_sees": "Question + Answer v1 + Feedback v1",
            "researcher_outputs": "Improved answer with evidence (attempt 2)",
            "critic_sees": "Question + Answer v1 + Feedback v1 + Answer v2",
            "critic_outputs": "Quality: good, Feedback: 'Much better!', STOP",
            "context_accumulated": ["Question", "Answer v1", "Feedback v1", "Answer v2", "Feedback v2"]
        }
    ]

    for iter_data in iterations:
        print(f"\n🔄 Iteration {iter_data['iteration']}:")
        print(f"   Researcher sees:    {iter_data['researcher_sees']}")
        print(f"   Researcher outputs: {iter_data['researcher_outputs']}")
        print(f"   Critic sees:        {iter_data['critic_sees']}")
        print(f"   Critic outputs:     {iter_data['critic_outputs']}")
        print(f"   Context size:       {len(iter_data['context_accumulated'])} items")

    print("\n" + "─"*70)

    # TODO 4.2: Review key insights about state management
    print("\n💡 Key Insights:")
    print("   • Conversation history grows with each iteration")
    print("   • Researcher automatically sees all previous feedback")
    print("   • Critic sees all previous attempts and feedback")
    print("   • No manual context passing required")
    print("   • InvocationContext persists state across iterations")

    print("\n📝 State Persistence Pattern:")
    print("   • Loop iteration counter: Tracked by LoopAgentState")
    print("   • Conversation history: Accumulated automatically")
    print("   • Custom state: Can be stored in InvocationContext")
    print("   • Each agent builds on full history")

    # TODO 4.3: Compare to SequentialAgent from Lesson 3
    print("\n🔍 Comparison to SequentialAgent (Lesson 3):")
    print("   • SequentialAgent: One-pass through agents")
    print("   • LoopAgent: Multiple passes, iterative refinement")
    print("   • Both accumulate context, but LoopAgent enables improvement cycles")

    print("\n" + "="*70 + "\n")


# ============================================================================
# TODO 5: Complete Iterative Refinement Workflow (~15 min)
# ============================================================================
# Goal: Implement end-to-end research refinement with LoopAgent
# Pattern: Question → Loop(Research → Critique) → Refined Answer
# Key: Demonstrate complete workflow showing progressive improvement
#
# INSTRUCTIONS:
# 1. Complete the run_iterative_refinement_workflow function
# 2. Create the refinement loop using create_refinement_loop()
# 3. Show the workflow structure and execution flow
# 4. Demonstrate termination and state management
# 5. Display workflow summary
#
# HINT: This brings together all previous TODOs into one workflow
# ============================================================================

async def run_iterative_refinement_workflow(question: ResearchQuestion):
    """
    Complete iterative refinement workflow using LoopAgent.

    This demonstrates the full pattern:
    1. Create LoopAgent with researcher + critic
    2. Submit research question
    3. Loop iteratively refines answer
    4. Terminates when quality met or max iterations
    5. Return best answer achieved
    """
    print("\n" + "="*70)
    print("COMPLETE ITERATIVE REFINEMENT WORKFLOW")
    print("="*70)

    # TODO 5.1: Create the refinement loop
    print("\n1️⃣  Creating LoopAgent for iterative refinement...")
    model_name = os.getenv("MODEL_NAME", "gemini-3.8-flash")
    # refinement_loop = create_refinement_loop(
    #     model_name=model_name,
    #     max_iterations=question.max_iterations
    # )
    # print(f"   ✓ LoopAgent created with max_iterations={question.max_iterations}")
    # print(f"   ✓ Model: {model_name}")
    # print(f"   ✓ Sub-agents: ResearcherAgent + CriticAgent")

    # TODO 5.2: Display workflow structure
    print("\n2️⃣  Workflow Structure:")
    print("   ┌─────────────────────────────────────┐")
    print("   │  Start: Research Question           │")
    print("   └─────────────────────────────────────┘")
    print("                   ↓")
    print("   ┌─────────────────────────────────────┐")
    print("   │  Loop Start (Iteration 1, 2, 3...)  │")
    print("   │  ┌───────────────────────────────┐  │")
    print("   │  │ ResearcherAgent               │  │")
    print("   │  │ → Generate/improve answer     │  │")
    print("   │  └───────────────────────────────┘  │")
    print("   │              ↓                       │")
    print("   │  ┌───────────────────────────────┐  │")
    print("   │  │ CriticAgent                   │  │")
    print("   │  │ → Evaluate quality            │  │")
    print("   │  │ → Provide feedback            │  │")
    print("   │  │ → Decide: continue or stop?   │  │")
    print("   │  └───────────────────────────────┘  │")
    print("   │              ↓                       │")
    print("   │  Quality met? → Yes: escalate=True  │")
    print("   │              → No: escalate=False   │")
    print("   │              ← Loop back if False   │")
    print("   └─────────────────────────────────────┘")
    print("                   ↓")
    print("   ┌─────────────────────────────────────┐")
    print("   │  End: Best Answer Achieved          │")
    print("   └─────────────────────────────────────┘")

    # TODO 5.3: Demonstrate conceptual execution
    print("\n3️⃣  Conceptual Execution with Sample Question...")
    print(f"   Question: {question.question}")
    print(f"   Max Iterations: {question.max_iterations}")
    print(f"   Quality Threshold: {question.min_quality.value}")

    print("\n" + "─"*70)
    print("Iteration-by-Iteration Refinement:")
    print("─"*70)

    # Simulate iterations conceptually
    iterations = [
        {
            "num": 1,
            "researcher": "Initial answer with 3 key points",
            "critic_quality": "needs_improvement",
            "critic_feedback": "Add more evidence and examples",
            "escalate": False,
            "reason": "Quality below threshold, continue refining"
        },
        {
            "num": 2,
            "researcher": "Improved answer with evidence and 2 examples",
            "critic_quality": "good",
            "critic_feedback": "Much better! Meets quality criteria",
            "escalate": True,
            "reason": "Quality threshold met, stop loop"
        }
    ]

    for iter_data in iterations:
        print(f"\n🔄 Iteration {iter_data['num']}:")
        print(f"   Researcher:  {iter_data['researcher']}")
        print(f"   Critic:      Quality = {iter_data['critic_quality']}")
        print(f"   Feedback:    {iter_data['critic_feedback']}")
        print(f"   Escalate:    {iter_data['escalate']}")
        print(f"   Result:      {iter_data['reason']}")

        if iter_data['escalate']:
            print(f"\n   ✅ Loop terminated - Quality threshold met!")
            break

    # TODO 5.4: Show termination conditions
    print("\n" + "─"*70)
    print("\n4️⃣  Termination Conditions:")
    demonstrate_termination_logic()

    # TODO 5.5: Show state management
    print("\n5️⃣  State Management:")
    demonstrate_state_management()

    # TODO 5.6: Display workflow summary
    print("\n6️⃣  Workflow Summary:")
    print(f"   • Question: {question.question}")
    print(f"   • Pattern: LoopAgent iterative refinement")
    print(f"   • Agents: Researcher (generator) + Critic (validator)")
    print(f"   • Termination: Quality-based (escalate) OR max_iterations")
    print(f"   • State: Persistent across iterations")
    print(f"   • Result: Progressively refined answer")

    print("\n" + "="*70)
    print("✅ Iterative refinement workflow demonstration complete")
    print("="*70 + "\n")

    # TODO 5.7: Return result
    # return {
    #     "status": "completed",
    #     "iterations_run": 2,
    #     "final_quality": "good",
    #     "pattern": "LoopAgent iterative refinement"
    # }

    # REMOVE THIS PLACEHOLDER when you implement above
    print("TODO 5: Complete the workflow implementation")
    return {"status": "not_implemented"}


# ============================================================================
# Main Execution
# ============================================================================

async def main():
    """Main execution demonstrating all TODOs"""

    print("\n" + "🔄"*35)
    print(" "*12 + "LESSON 4: ITERATIVE REFINEMENT")
    print(" "*15 + "LoopAgent with Vertex AI Gemini")
    print("🔄"*35 + "\n")

    # Sample research question
    question = ResearchQuestion(
        question="How does machine learning improve code review efficiency?",
        context="Focus on automated tools and developer productivity",
        min_quality=QualityLevel.GOOD,
        max_iterations=3
    )

    print("="*70)
    print("TODO 1: Define Agents for Iterative Loop")
    print("="*70)
    print("Complete the two agent classes:")
    print("• ResearcherAgent - Generates and refines answers")
    print("• CriticAgent - Evaluates quality and provides feedback")
    print("\nCritic's should_stop field controls loop termination.")

    print("\n" + "="*70)
    print("TODO 2: Build LoopAgent with Termination Conditions")
    print("="*70)
    print("Complete create_refinement_loop() function:")
    print("• Create ResearcherAgent and CriticAgent instances")
    print("• Build LoopAgent with both as sub_agents")
    print("• Configure max_iterations safety limit")

    print("\n" + "="*70)
    print("TODO 3: Implement Quality-Based Termination")
    print("="*70)
    demonstrate_termination_logic()

    print("\n" + "="*70)
    print("TODO 4: State Management Across Iterations")
    print("="*70)
    demonstrate_state_management()

    print("\n" + "="*70)
    print("TODO 5: Complete Iterative Refinement Workflow")
    print("="*70)
    await run_iterative_refinement_workflow(question)

    print("\n" + "🎓"*35)
    print(" "*15 + "LESSON 4 COMPLETE!")
    print(" "*10 + "You've learned LoopAgent iterative refinement")
    print("🎓"*35 + "\n")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
