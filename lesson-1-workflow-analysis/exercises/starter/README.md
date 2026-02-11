# Lesson 1: Workflow Analysis & Task Decomposition
## Optimized Starter Code - Pedagogical Approach

**Duration**: 90-120 minutes
**TODOs**: 15 focused implementation points
**Learning Strategy**: Deep implementation of ONE agent + pattern observation

---

## 🎯 Learning Philosophy

### Pattern Recognition Over Fill-in-Blanks

Instead of implementing every detail across three agents, you'll:
1. **Deeply implement** the TaskAnalyzer agent (~60 min)
2. **Wire up** the sequential workflow in main.py (~15 min)
3. **Observe patterns** in coordinator and validator (provided as reference)

This approach teaches you to **recognize and apply patterns**, not just fill in blanks.

---

## 📋 TODO Breakdown (15 Total)

### **main.py** (7 TODOs) - Workflow Coordination
**Time**: 15-20 minutes

- **TODO 1a**: Initialize the three agents
- **TODO 2a**: Call analyzer.analyze_task()
- **TODO 2b**: Call coordinator.create_workflow_plan()
- **TODO 2c**: Call validator.validate_workflow()
- **TODO 3a**: Display analysis summary
- **TODO 3b**: Display execution sequence
- **TODO 3c**: Display validation results

**Focus**: Understanding the sequential workflow pattern

---

### **agents/analyzer.py** (8 TODOs) - Deep Implementation
**Time**: 60-75 minutes

#### ADK Integration (TODOs 1a-1c)
- **TODO 1a**: Initialize Vertex AI
- **TODO 1b**: Create genai.Client
- **TODO 1c**: Create LlmAgent with appropriate instruction

#### LLM-Based Analysis (TODOs 2a-2d)
- **TODO 2a**: Create structured prompt (provided scaffold)
- **TODO 2b**: Call self.llm_agent.generate()
- **TODO 2c**: Parse JSON response
- **TODO 2d**: Create and return AnalysisResult

#### Rule-Based Fallback (TODOs 3a-3d)
- **TODO 3a**: Understand pattern detection (example provided)
- **TODO 3b**: Add venue pattern
- **TODO 3c**: Add catering pattern
- **TODO 3d**: Add activity pattern

#### Quality Metrics (TODOs 4-5)
- **TODO 4**: Calculate complexity score
- **TODO 5**: Identify risk factors

**Focus**: Learning the complete agent pattern

---

### **agents/coordinator.py** (0 TODOs) - Observe Only
**Provided complete** - Study these patterns:
- Topological sorting for dependency sequencing
- Resource allocation based on skills
- Milestone scheduling with complexity buffers
- Quality gate definition
- Contingency planning

**Time**: 10-15 minutes review
**Focus**: Pattern observation - you'll use these techniques in later lessons

---

### **agents/validator.py** (0 TODOs) - Observe Only
**Provided complete** - Study these patterns:
- Multi-dimensional validation (completeness, feasibility, confidence)
- Weighted scoring systems
- Actionable suggestion generation

**Time**: 10-15 minutes review
**Focus**: Pattern observation - validator pattern used throughout the course

---

## ⏱️ Recommended Timeline

### Phase 1: Conceptual Learning (20-30 min)
- Read the lesson materials
- Understand the three-agent architecture
- Review the sequential workflow pattern

### Phase 2: Hands-On Implementation (60-75 min)
- **15 min**: Complete main.py TODOs (workflow wiring)
- **45-60 min**: Complete analyzer.py TODOs (deep implementation)
- **Test**: Run and verify your implementation works

### Phase 3: Pattern Observation & Reflection (15-20 min)
- **10 min**: Review coordinator.py - observe dependency management
- **10 min**: Review validator.py - observe multi-criteria evaluation
- **5 min**: Test with different task descriptions

**Total**: 95-125 minutes (within 90-120 min target)

---

## ✅ Learning Objectives Mapping

| Objective | How You'll Achieve It |
|-----------|----------------------|
| **1. Decompose tasks** | Implement pattern detection in analyzer._analyze_with_rules() |
| **2. Identify agent types** | See three distinct agent roles: analyzer, coordinator, validator |
| **3. Use ADK** | Initialize and use LlmAgent in analyzer.__init__() and _analyze_with_adk() |
| **4. Decompose into responsibilities** | Wire up the sequential workflow in main.py |
| **5. Illustrate coordination** | See context passing: analysis → plan → validation |

---

## 🎓 Pedagogical Benefits

### Why This Approach Works

**1. Reduced Cognitive Load**
- 15 focused TODOs vs. 118 scattered ones
- Students can hold the mental model in working memory
- Clear progression: setup → analyze → coordinate → validate

**2. Pattern Recognition**
- Implement analyzer completely = learn the pattern
- Observe coordinator and validator = recognize the pattern
- Apply in later lessons = demonstrate mastery

**3. Production-Ready Mindset**
- Learn to use reference implementations
- Understand code by reading, not just writing
- Real-world practice: most code you work with is written by others

**4. Time-Appropriate Scope**
- Achievable in 90-120 minutes
- Students finish with accomplishment, not exhaustion
- Leaves mental energy for understanding, not just completing

---

## 🚀 Getting Started

### 1. Set Up Your Environment
```bash
# Activate your venv
source /path/to/.venv/bin/activate

# Set your GCP project ID
export PROJECT_ID="your-gcp-project-id"

# Verify ADK is installed
python -c "from google.adk.agents import LlmAgent; print('✓ Ready')"
```

### 2. Start with main.py
- Read through the file
- Understand the sequential workflow structure
- Complete TODO 1a (initialize agents)
- Run to verify agents initialize

### 3. Implement analyzer.py
- Start with TODO 1 (ADK initialization)
- Move to TODO 2 (LLM-based analysis)
- Then TODO 3 (rule-based fallback)
- Finally TODOs 4-5 (quality metrics)

### 4. Complete main.py workflow
- Wire up the three calls (TODOs 2a-2c)
- Display results (TODOs 3a-3c)
- Test with different tasks

### 5. Observe Patterns
- Review coordinator.py - how does it sequence tasks?
- Review validator.py - how does it evaluate quality?
- Recognize: these follow the same structure as analyzer

---

## 🎬 For Instructors

### Filming Guide Alignment
The optimized starter aligns with the filming guide philosophy:
- **Scene 3**: "Show analyzer in detail, mention others follow this pattern"
- **Students**: Implement analyzer in detail, observe others follow the pattern

### Assessment Criteria
- **Functionality (40%)**: Does the workflow execute end-to-end?
- **Code Quality (30%)**: Is the implementation clean and well-structured?
- **Pattern Recognition (20%)**: Can students articulate the agent pattern?
- **Testing (10%)**: Did they test with different inputs?

---

## 📚 Next Steps

After completing this lesson, you'll be ready for:
- **Lesson 2**: Formalizing workflows as code-first models
- **Lesson 3**: Advanced ADK implementation patterns
- **Lessons 4-8**: Specific workflow patterns building on this foundation

The patterns you observe in coordinator and validator will be explicitly taught and practiced in those lessons.

---

**Remember**: The goal isn't to implement everything perfectly. It's to understand the pattern deeply enough to recognize and apply it in new contexts. That's how you become an effective agentic AI engineer.
