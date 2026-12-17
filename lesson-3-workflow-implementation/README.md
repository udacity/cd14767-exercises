# Lesson 3: Implementing Agentic Workflows with ADK

## Learning Objectives
By the end of this lesson, you will be able to:
1. Define agent classes and their components
2. Integrate LLM calls to Vertex AI Gemini
3. Utilize ADK's SequentialAgent and ParallelAgent
4. Coordinate multi-step agent execution
5. Test small multi-step agent workflows

## Practical Exercise: Customer Support Ticket Processing

You'll build a small multi-step agent that classifies support tickets, routes each one to a resolver, and formats the result, using ADK's `LlmAgent`, `SequentialAgent` and `ParallelAgent` with Vertex AI Gemini.

## Exercise Structure

- `exercises/starter/main.py`: the starter code, with 5 TODOs
- `exercises/starter/README.md`: the TODOs, step by step
- `exercises/solution/main.py`: the reference solution

## Getting Started

Read `exercises/starter/README.md`, then run the starter:

```bash
cd lesson-3-workflow-implementation/exercises/starter
python main.py
```
