# Lesson 2: Workflow Modeling and Orchestration

**Estimated Time**: 90-100 minutes
**Approach**: Design-first workflow learning
**TODOs**: 8 focused exercises (6 + 2)

## 🎯 Learning Objectives

By completing this lesson, you will:

1. ✅ **Design** complex workflow patterns with conditional branching
2. ✅ **Implement** state transitions and workflow orchestration
3. ✅ **Create** adaptive workflows that respond to changing conditions
4. ✅ **Model** multi-agent collaboration patterns
5. ✅ **Design** error handling and recovery workflows

## 🌟 What Makes This Lesson Different

### **Design-First Philosophy**

Unlike Lesson 1 where you built agent components, **Lesson 2 focuses on workflow DESIGN**:

- **Lesson 1**: Build agent infrastructure (tools, memory, analyzers)
- **Lesson 2**: Design workflows that orchestrate agents
- **Lesson 3**: Implement with ADK framework

**Key Insight**: Good workflow design is more valuable than perfect implementation.

### **Infrastructure Provided**

You have complete, production-ready infrastructure:

- ✅ `workflow_modeler.py` - Executes your workflow designs
- ✅ `state_manager.py` - Manages workflow state and persistence
- ✅ `orchestrator.py` - Coordinates multi-agent execution
- ✅ `recovery_handler.py` - Handles errors and recovery
- ✅ `models/event_models.py` - Data structures

**Your Job**: Design workflows that use this infrastructure effectively.

## 📁 Project Structure

```
starter/
├── main.py                    # 6 TODOs - Your main work (73 min)
├── workflow_models.py         # 2 TODOs - Design practice (25 min)
├── workflow_modeler.py        # ✅ Complete - Observe only
├── state_manager.py           # ✅ Complete - Observe only
├── orchestrator.py            # ✅ Complete - Observe only
├── recovery_handler.py        # ✅ Complete - Observe only
├── models/
│   └── event_models.py        # ✅ Complete - Observe only
└── README.md                  # This file
```

## 📝 TODO Breakdown

### **File 1: main.py** (6 TODOs - 73 minutes)

Focus: Practical workflow implementation

| TODO | Task | Time | Skills |
|------|------|------|--------|
| 1 | Design simple sequential workflow | 12 min | Sequential flow, node connections |
| 2 | Add conditional branching | 12 min | Decision points, conditions |
| 3 | Design parallel execution | 12 min | Concurrent tasks, aggregation |
| 4 | Wire up orchestration + error handling | 15 min | Multi-agent coordination, recovery |
| 5 | Test complete workflows (corporate & public) | 12 min | End-to-end workflow testing |
| 6 | Analyze workflow performance | 10 min | Metrics and optimization |

### **File 2: workflow_models.py** (2 TODOs - 25 minutes)

Focus: Workflow design patterns

| TODO | Task | Time | Skills |
|------|------|------|--------|
| 1 | Define basic event workflow structure | 10 min | Sequential + parallel design |
| 2 | Define vendor selection workflow with branching | 15 min | Conditional branching design |

## 🚀 Getting Started

### **Step 1: Understand the Infrastructure** (10 minutes)

Before writing code, explore the provided infrastructure:

```bash
# Read the infrastructure files to understand capabilities:
# 1. models/event_models.py - What data structures are available?
# 2. workflow_modeler.py - How are workflows executed?
# 3. orchestrator.py - How are agents coordinated?
# 4. recovery_handler.py - How are errors handled?
```

**Key Patterns to Notice**:
- **Observer Pattern**: WorkflowModeler executes designs
- **State Pattern**: StateManager tracks workflow state
- **Orchestrator Pattern**: MultiAgentOrchestrator coordinates agents
- **Strategy Pattern**: RecoveryHandler chooses recovery strategies

### **Step 2: Complete main.py** (73 minutes)

Complete TODOs 1-6 in order:

```bash
# Run after each TODO to test
python main.py
```

**Tips**:
- Read each TODO's documentation carefully
- Use the hints provided in comments
- Test incrementally - don't complete all TODOs before testing
- Focus on workflow DESIGN, not perfect code

### **Step 3: Design Workflows in workflow_models.py** (25 minutes)

Complete TODOs 1-2:

```bash
# Test your workflow designs
python workflow_models.py
```

### **Step 4: Review and Refine** (10 minutes)

- Run the complete solution to see all patterns working
- Compare your design to the solution
- Identify optimization opportunities

## 🎓 Learning Strategy

### **Phase 1: Conceptual Understanding** (10-15 min)

- Explore infrastructure code
- Understand workflow patterns
- Read all TODO descriptions

### **Phase 2: Implementation** (73 min)

- Complete main.py TODOs 1-6
- Test each TODO as you complete it
- Use solution as reference if stuck

### **Phase 3: Design Practice** (25 min)

- Complete workflow_models.py TODOs 1-2
- Focus on design thinking
- Consider real-world scenarios

### **Phase 4: Reflection** (10 min)

- Review your implementations
- Compare with solution
- Note design decisions and tradeoffs

## 💡 Key Concepts

### **1. Workflow Node Types**

```python
NodeType.SEQUENTIAL    # One task after another
NodeType.CONDITIONAL   # Branch based on conditions
NodeType.PARALLEL      # Multiple tasks concurrently
NodeType.DECISION      # Complex routing decisions
NodeType.ERROR_HANDLER # Error detection and handling
```

### **2. Workflow Design Principles**

✅ **Simplicity**: Keep workflows understandable
✅ **Resilience**: Design for failures
✅ **Modularity**: Reusable workflow components
✅ **Observability**: Track state and metrics
✅ **Adaptability**: Respond to changing conditions

### **3. State Management**

Workflows track:
- Current execution state
- State transition history
- Checkpoints for recovery
- Error logs
- Performance metrics

### **4. Multi-Agent Coordination**

Orchestrator patterns:
- Sequential execution (one agent after another)
- Parallel execution (multiple agents concurrently)
- Conditional routing (different agents for different scenarios)
- Result aggregation (combining agent outputs)

## 🔍 Common Patterns

### **Sequential Workflow**
```
Start → Task A → Task B → Task C → End
```

### **Conditional Workflow**
```
Start → Decision → Corporate Path
                 → Public Path
```

### **Parallel Workflow**
```
Start → Fan-out → [Task A, Task B, Task C] → Fan-in → End
```

### **Recovery Workflow**
```
Error → Detect → Assess → Recover → Validate → Continue
```

## 📊 Success Criteria

You'll know you're successful when:

- ✅ All 8 TODOs are complete
- ✅ Workflows execute without errors
- ✅ You understand workflow design patterns
- ✅ You can explain your design decisions
- ✅ You can identify workflow bottlenecks
- ✅ You can design error recovery strategies

## 🔗 Connection to Other Lessons

### **From Lesson 1**
- You learned to build agent components
- You implemented tools, memory, and analysis
- You focused on agent IMPLEMENTATION

### **In Lesson 2**
- You design workflows that coordinate agents
- You focus on workflow DESIGN patterns
- You learn orchestration and state management

### **To Lesson 3**
- You'll implement these patterns in ADK
- You'll use ADK's workflow features
- You'll deploy to production

**Progression**: Build Agents → Design Workflows → Implement with ADK

## 🛠️ Troubleshooting

### **Import Errors**

```bash
# Ensure you're in the correct directory
cd exercises/starter

# Run from the starter directory
python main.py
```

### **NotImplementedError**

This is expected! It means you haven't completed that TODO yet.

### **Workflow Doesn't Execute**

Check:
- ✅ All nodes have unique node_ids
- ✅ next_node_id references exist
- ✅ Actions are registered with modeler
- ✅ Entry node is specified in execute_workflow()

### **Context Data Missing**

Remember:
- Actions receive context dict
- Actions should return updated context
- Use context.get() for safe access
- Update context with new data

## 📚 Additional Resources

- **Workflow Patterns**: Review workflow_modeler.py for execution logic
- **State Management**: Review state_manager.py for persistence patterns
- **Recovery Strategies**: Review recovery_handler.py for error handling
- **Solution**: Check ../solution/ if stuck

## ⏱️ Time Management

**Target**: 90-100 minutes total

| Phase | Time | Activity |
|-------|------|----------|
| Setup & Exploration | 10-15 min | Understand infrastructure |
| main.py TODOs 1-3 | 36 min | Core workflow patterns |
| main.py TODOs 4-6 | 37 min | Integration and testing |
| workflow_models.py | 25 min | Design practice |
| Review & Reflection | 10 min | Compare with solution |

**Tips**:
- Set a timer for each TODO
- Don't get stuck - use solution as reference
- Focus on learning, not perfection
- Each TODO is designed to be completable in its time budget

## 🎯 Final Thoughts

**Remember**: This lesson is about DESIGN THINKING, not coding perfection.

The infrastructure is provided so you can focus on:
- How workflows should be structured
- When to use different node types
- How to handle errors gracefully
- How to coordinate multiple agents
- How to measure and optimize performance

**Your goal**: Develop intuition for good workflow design that you'll apply in Lesson 3 and beyond.

---

**Ready to start?**

1. Read the infrastructure code (10 min)
2. Open main.py and start with TODO 1
3. Test frequently
4. Have fun designing workflows!

**Need help?** Check the solution in ../solution/
