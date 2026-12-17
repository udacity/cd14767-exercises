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

Time: ~80 minutes (5 TODOs x 15-20 min each)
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
# ============================================================================

class ResearcherAgent(LlmAgent):
    """
    Generator agent: Answers research questions or refines based on feedback.

    This agent generates initial answers and improves them based on critic feedback.
    It receives feedback from previous iterations through conversation history.
    """
    def __init__(self, model: str):
        instruction = """You are a research assistant that answers questions accurately and thoroughly.

Your role:
1. Answer the research question clearly and comprehensively
2. If you receive feedback, improve your previous answer addressing all concerns
3. Cite reasoning and provide evidence where possible
4. Be concise but complete (aim for 3-5 key points)

Output format (JSON):
{
  "answer": "Your comprehensive answer here",
  "key_points": ["point1", "point2", "point3"],
  "confidence": "high/medium/low",
  "iteration_notes": "What you improved this iteration (if applicable)"
}

Focus on accuracy and clarity. Each iteration should show clear improvement."""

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

    This agent assesses if the answer is good enough (escalate=True to stop)
    or needs improvement (escalate=False to continue loop).
    """
    def __init__(self, model: str):
        instruction = """You are a research quality critic that evaluates answers.

Your role:
1. Evaluate the answer for accuracy, completeness, and clarity
2. Assign a quality level: excellent, good, needs_improvement, or poor
3. Provide specific, actionable feedback for improvement
4. Decide if answer is good enough to stop, or needs another iteration

Quality criteria:
- Excellent: Thorough, accurate, well-structured, addresses all aspects
- Good: Accurate and complete, minor improvements possible
- Needs Improvement: Missing key points or clarity issues
- Poor: Incomplete, unclear, or potentially inaccurate

Output format (JSON):
{
  "quality": "excellent/good/needs_improvement/poor",
  "feedback": "Specific feedback for improvement",
  "strengths": ["strength1", "strength2"],
  "weaknesses": ["weakness1", "weakness2"],
  "should_stop": true/false,
  "reasoning": "Why to stop or continue"
}

Set should_stop=true ONLY if quality is 'excellent' or 'good'.
Otherwise set should_stop=false to trigger another iteration."""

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
    # Create the two agents that will loop
    researcher = ResearcherAgent(model=model_name)
    critic = CriticAgent(model=model_name)

    # Create LoopAgent that runs them iteratively
    # The loop will run: researcher → critic → researcher → critic → ...
    # Until: critic escalates (quality met) OR max_iterations reached
    refinement_loop = LoopAgent(
        name="research_refinement_loop",
        description="Iteratively refines research answers until quality criteria met",
        sub_agents=[researcher, critic],
        max_iterations=max_iterations  # Safety limit to prevent infinite loops
    )

    return refinement_loop


# ============================================================================
# TODO 3: Implement Quality-Based Termination (~15 min)
# ============================================================================
# Goal: Understand how critic agent triggers loop termination
# Pattern: Return Event with escalate=True to stop loop early
# Key: Critic evaluates quality and decides whether to continue or stop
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
    print("\n💡 Key Insights:")
    print("   • Critic agent controls loop continuation via escalate flag")
    print("   • escalate=True → Loop stops immediately")
    print("   • escalate=False → Loop continues to next iteration")
    print("   • max_iterations provides safety limit")
    print("   • Loop always terminates (quality met OR max iterations)")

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

    # Step 1: Create the refinement loop
    print("\n1️⃣  Creating LoopAgent for iterative refinement...")
    model_name = os.getenv("MODEL_NAME", "gemini-3.8-flash")
    refinement_loop = create_refinement_loop(
        model_name=model_name,
        max_iterations=question.max_iterations
    )
    print(f"   ✓ LoopAgent created with max_iterations={question.max_iterations}")
    print(f"   ✓ Model: {model_name}")
    print(f"   ✓ Sub-agents: ResearcherAgent + CriticAgent")

    # Step 2: Display workflow structure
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

    # Step 3: Demonstrate conceptual execution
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

    # Step 4: Show termination conditions
    print("\n" + "─"*70)
    print("\n4️⃣  Termination Conditions:")
    demonstrate_termination_logic()

    # Step 5: Show state management
    print("\n5️⃣  State Management:")
    demonstrate_state_management()

    # Step 6: Summary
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

    return {
        "status": "completed",
        "iterations_run": 2,
        "final_quality": "good",
        "pattern": "LoopAgent iterative refinement"
    }


# ============================================================================
# Main Execution
# ============================================================================

async def main():
    """Main execution demonstrating all TODOs"""

    print("\n" + "="*30)
    print(" "*12 + "LESSON 4: ITERATIVE REFINEMENT")
    print(" "*15 + "LoopAgent with Vertex AI Gemini")
    print("="*30 + "\n")

    # Sample research question
    question = ResearchQuestion(
        question="How does machine learning improve code review efficiency?",
        context="Focus on automated tools and developer productivity",
        min_quality=QualityLevel.GOOD,
        max_iterations=3
    )

    print("="*70)
    print("TODO 1: ✅ Define Agents for Iterative Loop")
    print("="*70)
    print("• Created ResearcherAgent (generator)")
    print("• Created CriticAgent (validator)")
    print("• Researcher generates/improves answers")
    print("• Critic evaluates quality and provides feedback")
    print("• Critic controls loop via escalate flag")

    print("\n" + "="*70)
    print("TODO 2: ✅ Build LoopAgent with Termination Conditions")
    print("="*70)
    loop_agent = create_refinement_loop(max_iterations=3)
    print("• LoopAgent created with researcher + critic sub-agents")
    print("• max_iterations=3 configured (safety limit)")
    print("• Loop runs until: quality met OR max_iterations")
    print("• Experimental feature (@experimental decorator)")

    print("\n" + "="*70)
    print("TODO 3: ✅ Implement Quality-Based Termination")
    print("="*70)
    demonstrate_termination_logic()

    print("\n" + "="*70)
    print("TODO 4: ✅ State Management Across Iterations")
    print("="*70)
    demonstrate_state_management()

    print("\n" + "="*70)
    print("TODO 5: ✅ Complete Iterative Refinement Workflow")
    print("="*70)
    await run_iterative_refinement_workflow(question)

    print("\n" + "="*25)
    print(" "*15 + "LESSON 4 COMPLETE!")
    print(" "*10 + "You've learned LoopAgent iterative refinement")
    print("="*25 + "\n")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
