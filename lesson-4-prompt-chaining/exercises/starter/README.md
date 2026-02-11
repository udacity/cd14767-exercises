# Lesson 4: Iterative Refinement with ADK LoopAgent

## Learning Objective

**Apply iterative refinement workflows using ADK's LoopAgent, implementing quality-based termination and state management for progressive improvement.**

## Overview

This lesson teaches you how to implement iterative refinement patterns using Google's Agent Development Kit (ADK) **LoopAgent**. You'll build a research workflow that progressively improves answers through repeated generator-critic cycles until quality criteria are met.

**Time Estimate:** ~80 minutes (5 TODOs × 15-20 min each)
**Recording Time:** 8 minutes (conceptual overview + key patterns)

**Important:** LoopAgent is marked as experimental (`@experimental` decorator) - it represents cutting-edge ADK capabilities.

## What You'll Learn

1. **Define agents for iterative loops** - Create generator (researcher) + validator (critic) pairs
2. **Build LoopAgent with termination conditions** - Configure max_iterations and escalate-based termination
3. **Implement quality-based early termination** - Use escalate flag to stop when quality is met
4. **Manage state across iterations** - Understand InvocationContext and conversation history accumulation
5. **Complete iterative refinement workflows** - End-to-end progressive improvement pattern

## How This Differs from Lesson 3

**Lesson 3 (SequentialAgent):** One-pass workflow through agents
- Agent1 → Agent2 → Agent3 → Done
- Linear progression, no iteration

**Lesson 4 (LoopAgent):** Iterative refinement with loops
- (Generator → Validator) × N iterations
- Progressive improvement through feedback cycles
- Terminates based on quality OR max iterations

## Prerequisites

- Completed Lesson 3 (Workflow Implementation with SequentialAgent)
- Understanding of ADK agent patterns (LlmAgent, workflow agents)
- Python 3.8+
- Google Cloud Project with Vertex AI enabled

## Setup

```bash
# Navigate to starter directory
cd course-2-agentic-workflows-adk/lesson-4-prompt-chaining/exercises/starter-streamlined

# Activate virtual environment (if not already active)
source ../../../../.venv/bin/activate  # macOS/Linux
# or
../../../../.venv/Scripts/activate  # Windows

# Run the starter code
python main.py
```

## Exercise Structure

### TODO 1: Define Agents for Iterative Loop (~15 min)

**Goal:** Create two complementary agents - generator and validator.

**Tasks:**
- Complete `ResearcherAgent` - generates initial answers and refines based on feedback
- Complete `CriticAgent` - evaluates quality and provides improvement feedback
- Understand generator-validator pattern for iterative refinement
- Learn how `should_stop` field maps to `escalate` flag

**Key Concepts:**
- **Generator pattern:** Creates/improves output based on feedback from history
- **Validator pattern:** Assesses quality and decides continue vs stop
- **Escalate flag:** `should_stop=true` → `escalate=True` → loop stops
- **Conversation history:** Previous iterations automatically available as context

**Example Pattern:**
```python
class ResearcherAgent(LlmAgent):
    def __init__(self, model: str):
        instruction = """Generate or improve answers.
        If you see feedback, address all concerns."""
        # Uses conversation history automatically

class CriticAgent(LlmAgent):
    def __init__(self, model: str):
        instruction = """Evaluate quality.
        Set should_stop=true if quality meets threshold.
        Set should_stop=false to continue loop."""
        # should_stop maps to escalate flag
```

### TODO 2: Build LoopAgent with Termination Conditions (~20 min)

**Goal:** Create LoopAgent that iterates until termination condition met.

**Tasks:**
- Complete `create_refinement_loop()` function
- Create instances of both agents
- Build LoopAgent with agents as sub_agents
- Configure max_iterations as safety limit
- Understand two termination conditions

**Key Concepts:**
- `LoopAgent(sub_agents=[gen, val], max_iterations=N)`
- Runs sub_agents in order repeatedly: gen → val → gen → val → ...
- **Termination condition 1:** Any sub_agent returns `escalate=True`
- **Termination condition 2:** `max_iterations` reached (safety)
- InvocationContext persists across all iterations

**Example Pattern:**
```python
def create_refinement_loop(max_iterations=3):
    researcher = ResearcherAgent(model="gemini-2.5-flash")
    critic = CriticAgent(model="gemini-2.5-flash")

    loop = LoopAgent(
        name="refinement_loop",
        sub_agents=[researcher, critic],
        max_iterations=max_iterations  # Safety limit
    )
    return loop
```

### TODO 3: Implement Quality-Based Termination (~15 min)

**Goal:** Understand how quality assessment triggers loop termination.

**Tasks:**
- Review `demonstrate_termination_logic()` function
- Understand escalate-based vs iteration-based termination
- See termination scenarios in action
- Learn best practices for termination logic

**Key Concepts:**
- **Quality-based termination:** Critic evaluates and escalates when satisfied
- **Iteration-based termination:** max_iterations prevents infinite loops
- **Best practice:** Always set max_iterations for safety
- **Escalate timing:** Can happen on first iteration (early success) or last (max limit)

**Termination Scenarios:**
1. **Early success:** Quality met on iteration 1 → escalate immediately
2. **Progressive improvement:** Quality met on iteration 2-3 → escalate when ready
3. **Max iterations:** Quality never met → loop stops at limit, return best attempt
4. **Partial quality:** Some criteria met → critic decides threshold

### TODO 4: State Management Across Iterations (~15 min)

**Goal:** Understand how context and state persist through loop iterations.

**Tasks:**
- Review `demonstrate_state_management()` function
- Understand InvocationContext persistence
- See conversation history accumulation
- Compare to SequentialAgent's context handling

**Key Concepts:**
- **InvocationContext:** Persists across all loop iterations
- **Conversation history:** Grows with each agent output
- **Automatic context passing:** Researcher sees all feedback automatically
- **State tracking:** LoopAgentState tracks iteration count and current sub-agent

**Context Accumulation:**
```
Iteration 1:
  Researcher sees: [Question]
  Researcher outputs: Answer v1
  Critic sees: [Question, Answer v1]
  Critic outputs: Feedback v1, should_stop=false

Iteration 2:
  Researcher sees: [Question, Answer v1, Feedback v1]
  Researcher outputs: Answer v2 (improved)
  Critic sees: [Question, Answer v1, Feedback v1, Answer v2]
  Critic outputs: Feedback v2, should_stop=true

→ Loop stops, conversation history has full refinement sequence
```

**Comparison:**
- **SequentialAgent:** Context accumulates, agents run once
- **LoopAgent:** Context accumulates, agents run multiple times
- **Both:** ADK handles context automatically, no manual passing needed

### TODO 5: Complete Iterative Refinement Workflow (~15 min)

**Goal:** Implement end-to-end research refinement workflow.

**Tasks:**
- Complete `run_iterative_refinement_workflow()` function
- Create refinement loop with create_refinement_loop()
- Show workflow structure visualization
- Demonstrate conceptual execution
- Display workflow summary

**Key Concepts:**
- Combines all previous TODOs into complete pattern
- Shows progressive quality improvement
- Demonstrates both termination conditions
- Highlights state management in action
- Production-ready pattern for iterative workflows

## Expected Output

When you run the completed code:

```
🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄
            LESSON 4: ITERATIVE REFINEMENT
               LoopAgent with Vertex AI Gemini
🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄🔄

======================================================================
TODO 1: Define Agents for Iterative Loop
======================================================================
...

======================================================================
TODO 5: Complete Iterative Refinement Workflow
======================================================================
...

🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓
               LESSON 4 COMPLETE!
        You've learned LoopAgent iterative refinement
🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓🎓
```

## Tips for Success

1. **Generator-Validator Pattern:** Keep roles clear - generator creates, validator evaluates
2. **Quality Thresholds:** Define clear criteria for when quality is "good enough"
3. **Max Iterations:** Always set a safety limit to prevent infinite loops (typically 3-5)
4. **Feedback Quality:** Critic should provide specific, actionable feedback
5. **Progressive Improvement:** Each iteration should show measurable improvement

## Common Issues

### Issue: Loop never terminates
**Solution:** Ensure critic returns `escalate=True` when quality threshold met. Always set max_iterations as safety net.

### Issue: All iterations use max_iterations limit
**Solution:** Quality threshold may be too high, or critic evaluation too strict. Review quality criteria.

### Issue: Researcher doesn't improve across iterations
**Solution:** Check that researcher instruction mentions using feedback. Verify conversation history includes critic feedback.

### Issue: Understanding escalate flag
**Solution:** Remember `escalate=True` → stop loop, `escalate=False` → continue. Critic's `should_stop` field maps to this.

## Real-World Use Cases

LoopAgent patterns are ideal for:

1. **Content Refinement:** Draft → Review → Revise until quality met
2. **Code Generation:** Generate → Test → Fix until tests pass
3. **Research Synthesis:** Research → Validate → Refine until comprehensive
4. **Data Validation:** Process → Check → Correct until valid
5. **Creative Workflows:** Create → Critique → Improve until satisfactory

## Alignment with Capstone

This lesson prepares you for the capstone project:
- Research question answering with quality validation
- Iterative refinement patterns for research assistants
- State management for complex workflows
- Production-ready LoopAgent patterns

The research domain directly aligns with capstone requirements.

## Next Steps

After completing this lesson:
1. Review solution in `../solution-streamlined/` for complete implementation
2. Experiment with different max_iterations values
3. Try different quality thresholds and termination criteria
4. Modify for different domains (code review, content generation, etc.)
5. Proceed to next lesson for advanced patterns

## Resources

- [ADK LoopAgent Source](https://github.com/google/adk-python/blob/main/src/google/adk/agents/loop_agent.py)
- [ADK Documentation](https://cloud.google.com/vertex-ai/docs/adk)
- [Iterative Refinement Patterns](https://cloud.google.com/vertex-ai/docs/generative-ai/iterative-workflows)
- [State Management in ADK](https://cloud.google.com/vertex-ai/docs/adk/agents#state)

---

**Time to Complete:** ~80 minutes
**Difficulty:** Intermediate
**Focus:** LoopAgent iterative refinement patterns
**Experimental Feature:** Yes (@experimental decorator)
