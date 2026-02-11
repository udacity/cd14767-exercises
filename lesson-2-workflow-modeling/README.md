# Lesson 2: Workflow Modeling with ADK

**Module**: C2.M2 | **Duration**: ~98 minutes | **TODOs**: 8

## Learning Objectives

By the end of this lesson, you will be able to:
1. Design sequential workflow patterns
2. Implement conditional branching based on runtime conditions
3. Create parallel execution workflows for efficiency
4. Orchestrate multiple agents for complex tasks
5. Handle errors and implement recovery strategies
6. Track and analyze workflow performance metrics

## Expected Time Commitment

### Total Duration: ~98 minutes

| File | TODOs | Time |
|------|-------|------|
| main.py | 6 | ~73 minutes |
| workflow_models.py | 2 | ~25 minutes |

### Time Breakdown by TODO

| TODO | Topic | Time |
|------|-------|------|
| 1 | Sequential Workflow | 12 min |
| 2 | Conditional Branching | 12 min |
| 3 | Parallel Execution | 12 min |
| 4 | Orchestration + Error Handling | 15 min |
| 5 | Complete Workflows | 12 min |
| 6 | Performance Analysis | 10 min |
| 7 | Basic Workflow Design (workflow_models.py) | 10 min |
| 8 | Conditional Workflow Design (workflow_models.py) | 15 min |

## Prerequisites

- Completed Lesson 1: Agentic Workflow Analysis
- Basic understanding of workflow patterns
- Familiarity with Python classes and functions

## Key Concept: Design vs Implementation

**Important**: This lesson focuses on **workflow DESIGN**, not infrastructure building.

The infrastructure files are **complete and ready to use**:
- `workflow_modeler.py` - Executes your workflow designs
- `state_manager.py` - Manages workflow state
- `orchestrator.py` - Coordinates multiple agents
- `recovery_handler.py` - Handles errors and recovery

**You design the workflows. The infrastructure executes them.**

## Overview

Building on Lesson 1's task decomposition concepts, this lesson teaches you to design sophisticated workflow models. You'll learn three core patterns:

### 1. Sequential Workflows
Tasks execute in order: A → B → C → D

```python
WorkflowNode(
    node_id="step_a",
    node_type=NodeType.SEQUENTIAL,
    next_node_id="step_b"
)
```

### 2. Conditional Workflows
Branch based on runtime conditions:

```python
WorkflowNode(
    node_id="decision",
    node_type=NodeType.CONDITIONAL,
    conditions={
        "event_type == 'corporate'": "premium_path",
        "event_type == 'public'": "community_path"
    }
)
```

### 3. Parallel Workflows
Execute independent tasks concurrently:

```python
WorkflowNode(
    node_id="parallel_tasks",
    node_type=NodeType.PARALLEL,
    parallel_nodes=["task_a", "task_b", "task_c"]
)
```

## Files in This Lesson

```
lesson-2-workflow-modeling/
├── README.md                    # This file
├── FILM_GUIDE.md               # Instructor recording guide
└── exercises/
    ├── starter/                 # Your starting point (8 TODOs)
    │   ├── main.py             # 6 TODOs - Main exercises
    │   ├── workflow_models.py  # 2 TODOs - Design practice
    │   ├── workflow_modeler.py # Infrastructure (complete)
    │   ├── state_manager.py    # Infrastructure (complete)
    │   ├── orchestrator.py     # Infrastructure (complete)
    │   ├── recovery_handler.py # Infrastructure (complete)
    │   └── models/
    │       └── event_models.py # Data models (complete)
    └── solution/               # Reference implementation
        ├── main.py             # All 6 TODOs completed
        └── workflow_models.py  # Both design TODOs completed
```

## Exercise Structure

### main.py TODOs (6 exercises)

1. **TODO 1: Sequential Workflow** - Design a 4-step sequential workflow
2. **TODO 2: Conditional Branching** - Add decision points for different event types
3. **TODO 3: Parallel Execution** - Run vendor selections concurrently
4. **TODO 4: Orchestration + Error Handling** - Coordinate agents and handle disruptions
5. **TODO 5: Complete Workflows** - Test end-to-end with corporate and public events
6. **TODO 6: Performance Analysis** - Track metrics and identify bottlenecks

### workflow_models.py TODOs (2 exercises)

1. **TODO 1: Basic Event Workflow** - Design workflow with sequential + parallel sections
2. **TODO 2: Vendor Selection Workflow** - Design conditional workflow with branching paths

## Getting Started

1. Open `starter/main.py`
2. Read TODO 1 carefully
3. Implement the sequential workflow
4. Run `python main.py` to test
5. Continue to TODO 2-6
6. Complete `workflow_models.py` TODOs 1-2
7. Compare with solution when done

## Running the Code

```bash
cd exercises/starter
python main.py
```

## Success Criteria

After completing this lesson, you should be able to:

- [ ] Create sequential workflows with connected nodes
- [ ] Implement conditional branching with multiple paths
- [ ] Design parallel execution for independent tasks
- [ ] Coordinate multiple agents through an orchestrator
- [ ] Handle errors with recovery strategies
- [ ] Track and analyze workflow performance

## Common Patterns

### Node Connection Pattern
```python
node_a.next_node_id = "node_b"  # Sequential chain
```

### Conditional Pattern
```python
conditions={
    "condition_1": "path_a",
    "condition_2": "path_b"
}
```

### Parallel Pattern
```python
parallel_nodes=["task_1", "task_2", "task_3"]
```

## Tips for Success

1. **Start simple** - Get sequential working before adding complexity
2. **Test incrementally** - Run after each TODO
3. **Read the hints** - Each TODO has detailed guidance
4. **Check the solution** - If stuck, peek at the solution file
5. **Focus on design** - The infrastructure handles execution

## Next Steps

After completing this lesson:
- **Lesson 3**: Workflow Implementation with ADK Framework
- **Lesson 4**: Prompt Chaining and Agent Communication
- **Lesson 5**: Intelligent Routing Patterns

The workflow design skills from this lesson are essential for the capstone project.
