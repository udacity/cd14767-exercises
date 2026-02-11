# Lesson 4: Iterative Refinement with ADK LoopAgent

**Module:** C2.M4 | **Duration:** ~80 minutes | **TODOs:** 5

## Learning Objectives

By the end of this lesson, you will be able to:
1. Define agents for iterative loops (generator + validator pattern)
2. Build LoopAgent with termination conditions
3. Implement quality-based early termination using escalate flag
4. Manage state across loop iterations
5. Create complete iterative refinement workflows

## Overview

This lesson teaches **LoopAgent** - ADK's pattern for iterative refinement workflows. Unlike SequentialAgent (one-pass), LoopAgent repeats until a quality threshold is met or max iterations reached.

### How LoopAgent Differs from SequentialAgent

| Pattern | SequentialAgent | LoopAgent |
|---------|-----------------|-----------|
| **Flow** | A → B → C → Done | (A → B) × N → Done |
| **Iterations** | One pass | Multiple passes |
| **Termination** | After last agent | When escalate=True OR max_iterations |
| **Use Case** | Pipelines | Iterative refinement |

### The Generator-Validator Pattern

```
┌────────────────────────────────────────┐
│  Question/Input                        │
└────────────────────────────────────────┘
             ↓
┌────────────────────────────────────────┐
│  LOOP (max N iterations)               │
│  ┌──────────────────────────────────┐  │
│  │ Generator (e.g., Researcher)     │  │
│  │ → Creates or improves output     │  │
│  └──────────────────────────────────┘  │
│             ↓                          │
│  ┌──────────────────────────────────┐  │
│  │ Validator (e.g., Critic)         │  │
│  │ → Evaluates quality              │  │
│  │ → Returns escalate=True to stop  │  │
│  │ → Returns escalate=False to loop │  │
│  └──────────────────────────────────┘  │
│             ↓                          │
│  Quality met? ─Yes→ Stop loop          │
│             └─No→ Loop back            │
└────────────────────────────────────────┘
             ↓
┌────────────────────────────────────────┐
│  Refined Output                        │
└────────────────────────────────────────┘
```

## Key Concepts

### 1. Termination Conditions
- **Explicit:** Validator returns `escalate=True` when quality threshold met
- **Implicit:** `max_iterations` reached (safety limit - always set this!)

### 2. State Management
- **InvocationContext** persists across all iterations
- **Conversation history** accumulates automatically
- Generator sees all previous feedback without manual passing

### 3. The escalate Flag
- `escalate=True` → Loop stops immediately
- `escalate=False` → Loop continues to next iteration
- Maps to validator's `should_stop` field in practice

## Practical Exercise: Research Refinement

You'll build a research answer refinement system:

- **ResearcherAgent** (Generator) - Answers questions, improves based on feedback
- **CriticAgent** (Validator) - Evaluates quality, provides feedback, decides stop/continue
- **LoopAgent** - Orchestrates the iteration until quality met

### Example Flow

```
Iteration 1:
  Researcher: Initial answer (basic)
  Critic: "needs_improvement" - Add more evidence
  → Continue

Iteration 2:
  Researcher: Improved answer (with evidence)
  Critic: "good" - Quality threshold met!
  → Stop (escalate=True)

Output: Refined, validated answer
```

## Files in This Lesson

```
lesson-4-prompt-chaining/
├── README.md                           # This file
├── FILM_GUIDE.md                       # Instructor recording guide
└── exercises/
    ├── starter/
    │   ├── main.py                     # 5 TODOs to complete
    │   └── README.md                   # Detailed exercise guide
    └── solution/
        ├── main.py                     # Complete implementation
        ├── loop-agent.png              # LoopAgent diagram
        ├── parallel-agent.png          # ParallelAgent diagram
        └── sequential-agent.png        # SequentialAgent diagram
```

## TODO Summary

| TODO | Topic | Time | Key Concept |
|------|-------|------|-------------|
| 1 | Define Agents | 15 min | Generator + Validator pattern |
| 2 | Build LoopAgent | 20 min | sub_agents, max_iterations |
| 3 | Termination Logic | 15 min | escalate flag, safety limits |
| 4 | State Management | 15 min | Context accumulation |
| 5 | Complete Workflow | 15 min | End-to-end integration |

## Getting Started

```bash
cd course-2-agentic-workflows-adk/lesson-4-prompt-chaining/exercises/starter
python main.py
```

## Success Criteria

After completing this lesson, you should be able to:

- [ ] Create generator and validator agents for iterative workflows
- [ ] Build LoopAgent with appropriate termination conditions
- [ ] Understand how escalate flag controls loop termination
- [ ] Explain how context persists across loop iterations
- [ ] Implement complete iterative refinement patterns

## Real-World Applications

LoopAgent patterns are ideal for:

| Use Case | Generator | Validator |
|----------|-----------|-----------|
| Content Refinement | Writer | Editor |
| Code Generation | Coder | Tester |
| Research Synthesis | Researcher | Fact-checker |
| Data Validation | Processor | Validator |
| Creative Work | Creator | Critic |

## Important Note

**LoopAgent is experimental** - marked with `@experimental` decorator. It represents cutting-edge ADK capabilities and may evolve in future releases.

## Next Steps

After completing this lesson:
- Review the solution implementation
- Experiment with different max_iterations values
- Try different quality thresholds
- Apply the pattern to your own use cases
- Proceed to Lesson 5 for advanced multi-agent patterns

---

**Time:** ~80 minutes | **Difficulty:** Intermediate | **Focus:** Iterative Refinement
