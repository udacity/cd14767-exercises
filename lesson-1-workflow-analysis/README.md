# Lesson 1: Understanding & Implementing Agentic Workflows

**Module**: C2.M1 | **Duration**: 90-120 minutes | **Type**: Conceptual + Implementation

## 🎯 Learning Objectives

By the end of this lesson, you will be able to:

1. **Explain how to decompose tasks** in an agentic workflow and identify how agents coordinate them
2. **Identify different agent types** and workflow patterns (chaining, routing, parallelization, etc.)
3. **Use ADK to define** a sample agentic workflow with multiple steps
4. **Decompose tasks** into individual ADK agent responsibilities
5. **Illustrate coordination** using ADK's structure for sequential execution

## ⏱️ Expected Time Commitment

### Total Duration: 90-120 minutes

#### Phase 1: Conceptual Learning (20-30 minutes)
- **10 min**: Understanding agents and their components
- **10 min**: Learning workflow patterns and coordination strategies
- **5-10 min**: Reviewing ADK architecture and capabilities

#### Phase 2: Hands-On Implementation (60-75 minutes)
- **15 min**: Setting up and exploring starter code
- **20 min**: Implementing Task Analyzer agent (TODOs 1-7)
- **20 min**: Building Workflow Coordinator (TODOs 6-12)
- **15 min**: Creating Output Validator (TODOs 6-12)
- **5-10 min**: Testing complete workflow with edge cases

#### Phase 3: Reflection & Extension (10-15 minutes)
- **5 min**: Testing with different inputs
- **5 min**: Reviewing solution code
- **5 min**: Documenting learnings and challenges

## 📚 What You'll Learn

### Conceptual Understanding
- **What is an agent?** - Core components and capabilities
- **Agent types by LLM interaction**: direct prompting, prompt augmentation, dynamic context, autonomous agents
- **Agent components**: persona, knowledge, prompting strategy, tools, interaction methods
- **What are agentic workflows?** - Multi-step, coordinated agent interactions
- **Workflow patterns overview**: chaining, routing, parallelization, evaluation, orchestration

### Practical Implementation
- **ADK basics**: Agent, Tool, Session, State, Memory components
- **Task decomposition**: Breaking complex problems into agent-manageable steps
- **Agent coordination**: Sequential execution and state management
- **Hands-on exercise**: Build your first multi-agent workflow

## 💡 Skills You'll Practice

- **Problem Decomposition**: Breaking complex tasks into manageable components
- **Dependency Analysis**: Understanding and mapping task dependencies
- **Resource Allocation**: Assigning resources and estimating effort
- **Risk Assessment**: Identifying and mitigating potential issues
- **Quality Validation**: Ensuring completeness and feasibility
- **Error Handling**: Implementing fallback mechanisms for robustness

## Exercise: Task Analysis Agent

You'll build a simple **Task Analysis Agent** that takes a complex request and breaks it down into manageable steps, demonstrating core workflow concepts.

### Scenario
**Input**: "Plan a company retreat for 50 employees including venue, catering, and team activities"
**Output**: Structured breakdown with agent responsibilities and coordination plan

### What You'll Build
1. **Analyzer Agent** - Breaks down complex requests into components
2. **Coordinator Agent** - Manages workflow sequence and dependencies  
3. **Validator Agent** - Ensures completeness and feasibility

## Before You Begin

### Setup Verification
```bash
# Verify ADK installation
python -c "from google.adk.agents import LlmAgent; print('✓ ADK ready')"

# Test Vertex AI access
python -c "from google import genai; print('✓ Vertex AI ready')"

# Check project ID
echo $PROJECT_ID  # Should show your GCP project
```

### Key Concepts to Review
- **Decomposition**: Breaking complex tasks into smaller, manageable parts
- **Coordination**: How agents pass data and manage dependencies
- **State Management**: Maintaining context across agent interactions
- **Workflow Patterns**: Different ways to organize agent interactions

## Exercise Structure

### Part 1: Conceptual Design (15 minutes)
- Analyze the retreat planning task
- Identify natural breakpoints and dependencies
- Design agent roles and responsibilities
- Map workflow sequence and data flow

### Part 2: ADK Implementation (25 minutes)
- Implement basic ADK agents using starter code
- Add task decomposition logic
- Test coordination between agents
- Validate complete workflow execution

## ✅ Success Criteria

By the end of this lesson, your implementation should:
- [ ] Successfully decompose complex tasks into structured steps
- [ ] Demonstrate agent coordination using ADK patterns
- [ ] Show clear separation of concerns between agents
- [ ] Execute complete workflow from input to structured output
- [ ] Display understanding of workflow visualization and labeling
- [ ] Handle edge cases gracefully with appropriate error messages
- [ ] Implement both ADK-based and rule-based fallback approaches

## 📁 Files in This Lesson

```
lesson-1-workflow-analysis/
├── README.md                    # This file - lesson overview and instructions
└── exercises/
    ├── starter/                 # Your starting point (36 TODOs to complete)
    │   ├── main.py             # Entry point with workflow orchestration
    │   ├── agents/
    │   │   ├── analyzer.py     # Task decomposition agent (12 TODOs)
    │   │   ├── coordinator.py  # Workflow coordination (12 TODOs)
    │   │   └── validator.py    # Output validation (12 TODOs)
    │   └── utils/
    │       └── workflow.py     # Data models and helpers (provided)
    └── solution/               # Complete reference implementation
        ├── main.py             # Fully implemented workflow
        └── agents/             # Complete agent implementations
            ├── analyzer.py     # With ADK integration and fallback
            ├── coordinator.py  # With topological sorting
            └── validator.py    # With comprehensive validation
```

## 🔍 Common Challenges & Tips

### Frequent Student Challenges:
1. **Dependency cycles** - Ensure your task dependencies don't create circular references
2. **Empty components** - Handle cases where no patterns match in rule-based analysis
3. **ADK initialization** - Remember to set PROJECT_ID environment variable
4. **Complexity scoring** - Balance between too simple (< 0.3) and too complex (> 0.9)

### Pro Tips:
- Start with rule-based implementation if ADK isn't available
- Test with edge cases early (empty input, unrealistic scope)
- Use the placeholder methods to see expected output structure
- Review the solution after completing your attempt, not before

## 📊 Assessment Rubric

Your implementation will be evaluated on:
- **Functionality (40%)**: Does it successfully decompose and coordinate tasks?
- **Code Quality (30%)**: Is the code well-organized and maintainable?
- **Error Handling (20%)**: Does it gracefully handle edge cases and errors?
- **Documentation (10%)**: Are your implementations clearly documented?

## Next Steps

After completing this lesson:
1. **Review your workflow design** - Did it handle edge cases?
2. **Test with different inputs** - Try various complex tasks
3. **Reflect on patterns** - What coordination challenges did you encounter?
4. **Prepare for Lesson 2** - You'll learn advanced modeling techniques

---

**Ready to start?** Open the [`exercises/starter/`](./exercises/starter/) folder and follow the instructions in `main.py` to begin your first agentic workflow implementation!