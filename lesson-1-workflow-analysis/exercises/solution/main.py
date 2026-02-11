#!/usr/bin/env python3
"""
Lesson 1: Understanding & Implementing Agentic Workflows
Task Analysis Agent - Main Entry Point

Learning Objectives:
1. Decompose complex tasks into agent-manageable steps
2. Implement basic agent coordination using ADK
3. Demonstrate workflow patterns in action

Your Task:
Build a Task Analysis Agent that breaks down complex requests into
structured, actionable plans with clear agent responsibilities.

Example Input: "Plan a company retreat for 50 employees including venue, catering, and team activities"
Expected Output: Structured breakdown with timeline, responsibilities, and coordination plan
"""

import os
import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from agents.analyzer import TaskAnalyzer
from agents.coordinator import WorkflowCoordinator
from agents.validator import OutputValidator
from utils.workflow import WorkflowResult, TaskRequest


def main():
    """
    Main workflow execution function.
    
    TODO 1: Initialize your agents
    TODO 2: Implement the workflow coordination
    TODO 3: Test with sample inputs
    """
    
    print("🎯 Lesson 1: Task Analysis Agent")
    print("=" * 50)
    
    # Get project ID from environment
    project_id = os.getenv('PROJECT_ID', 'your-gcp-project-id')
    print(f"📋 Project ID: {project_id}")
    
    # Sample complex task for analysis
    sample_tasks = [
        "Plan a company retreat for 50 employees including venue, catering, and team activities",
        "Launch a new product including market research, development, and marketing campaign",
        "Organize a conference with 200 attendees including speakers, logistics, and promotion"
    ]
    
    # Initialize your agents
    # Hint: Each agent needs the project_id for ADK initialization
    print("\n🔧 Initializing agents...")
    
    # Initialize analyzer agent
    analyzer = TaskAnalyzer(project_id)
    
    # Initialize coordinator agent  
    coordinator = WorkflowCoordinator(project_id)
    
    # Initialize validator agent
    validator = OutputValidator(project_id)
    
    print("✅ Agents initialized successfully")
    
    # TODO 2: Implement workflow coordination
    print("\n🔄 Processing tasks through workflow...")
    
    for i, task_description in enumerate(sample_tasks[:1]):  # Start with one task
        print(f"\n--- Task {i+1}: {task_description[:50]}... ---")
        
        # Create task request
        task_request = TaskRequest(
            description=task_description,
            complexity_level="medium",
            deadline_days=30,
            resource_constraints={}
        )
        
        # Step 1: Break down the task into components
        print("🔍 Step 1: Analyzing task components...")
        analysis_result = analyzer.analyze_task(task_request)
        print(f"✅ Analysis complete: {len(analysis_result.components)} components identified")
        
        # Step 2: Create coordination plan
        print("📋 Step 2: Creating coordination plan...")
        coordination_plan = coordinator.create_workflow_plan(analysis_result, task_request)
        print(f"✅ Coordination plan created with {len(coordination_plan.execution_sequence)} steps")
        
        # Step 3: Validate completeness and feasibility
        print("✅ Step 3: Validating output...")
        validation_result = validator.validate_workflow(coordination_plan)
        print(f"✅ Validation complete: {'Valid' if validation_result.is_valid else 'Invalid'} (Score: {validation_result.get_overall_score():.2f})")
        
        # Step 4: Present structured results
        print("📊 Step 4: Presenting results...")
        
        # Create complete workflow result
        workflow_result = WorkflowResult(
            workflow_id=f"workflow_{i+1}",
            task_request=task_request,
            analysis_result=analysis_result,
            workflow_plan=coordination_plan,
            validation_result=validation_result
        )
        
        # Display comprehensive results
        print("\n" + "="*60)
        print(f"📋 WORKFLOW ANALYSIS RESULTS - Task {i+1}")
        print("="*60)
        
        print(f"\n🎯 Task: {task_request.description}")
        print(f"⏱️  Deadline: {task_request.deadline_days} days")
        print(f"🔥 Complexity: {task_request.complexity_level}")
        
        print(f"\n📊 Analysis Summary:")
        print(f"   • Components: {len(analysis_result.components)}")
        print(f"   • Total Hours: {analysis_result.estimated_total_hours}")
        print(f"   • Complexity Score: {analysis_result.complexity_score:.2f}")
        print(f"   • Risk Factors: {len(analysis_result.risk_factors)}")
        
        print(f"\n🔗 Components & Dependencies:")
        for component in analysis_result.components:
            deps = ", ".join(component.dependencies) if component.dependencies else "None"
            print(f"   • {component.name} ({component.estimated_hours}h) - Deps: {deps}")
        
        print(f"\n⚠️  Risk Factors:")
        for risk in analysis_result.risk_factors:
            print(f"   • {risk}")
        
        print(f"\n📋 Execution Sequence:")
        for step_num, step in enumerate(coordination_plan.execution_sequence, 1):
            print(f"   {step_num}. {step}")
        
        print(f"\n✅ Validation Results:")
        print(f"   • Overall Score: {validation_result.get_overall_score():.2f}")
        print(f"   • Confidence: {validation_result.confidence_score:.2f}")
        print(f"   • Completeness: {validation_result.completeness_score:.2f}")
        print(f"   • Feasibility: {validation_result.feasibility_score:.2f}")
        
        if validation_result.validation_warnings:
            print(f"\n⚠️  Warnings:")
            for warning in validation_result.validation_warnings:
                print(f"   • {warning}")
        
        if validation_result.suggestions:
            print(f"\n💡 Suggestions:")
            for suggestion in validation_result.suggestions:
                print(f"   • {suggestion}")
        
        print(f"\n🎉 Workflow {'SUCCESS' if workflow_result.is_successful() else 'NEEDS ATTENTION'}")
        print("="*60)
    
    # Test workflow with edge cases
    print("\n🧪 Running validation tests...")
    
    # Test workflow with edge cases
    edge_cases = [
        "Plan something with no specific details",  # Vague input
        "Plan a Mars colony for 1 million people",  # Unrealistic scope
        "Simple task with basic requirements"  # Simple input
    ]
    
    print("\n🔍 Testing Edge Cases:")
    print("-" * 40)
    
    for case_num, edge_case in enumerate(edge_cases, 1):
        print(f"\n🧪 Edge Case {case_num}: {edge_case}")
        
        if not edge_case.strip():  # Handle empty input
            print("⚠️  Empty input detected - skipping analysis")
            continue
            
        try:
            # Create edge case task request
            edge_request = TaskRequest(
                description=edge_case,
                complexity_level="medium",
                deadline_days=30,
                resource_constraints={}
            )
            
            # Run through workflow
            edge_analysis = analyzer.analyze_task(edge_request)
            edge_plan = coordinator.create_workflow_plan(edge_analysis)
            edge_validation = validator.validate_workflow(edge_plan)
            
            print(f"   • Components: {len(edge_analysis.components)}")
            print(f"   • Complexity: {edge_analysis.complexity_score:.2f}")
            print(f"   • Validation: {'✅ Valid' if edge_validation.is_valid else '❌ Invalid'}")
            print(f"   • Score: {edge_validation.get_overall_score():.2f}")
            
            if edge_validation.validation_errors:
                print("   • Errors found:")
                for error in edge_validation.validation_errors[:2]:  # Show first 2 errors
                    print(f"     - {error}")
            
        except Exception as e:
            print(f"   ❌ Edge case failed: {str(e)}")
    
    print("\n✅ Edge case testing complete")
    
    print("\n🎉 Lesson 1 Complete!")
    print("\nNext Steps:")
    print("1. Review your workflow design - did it handle edge cases?")
    print("2. Test with different complex inputs")
    print("3. Prepare for Lesson 2: Advanced Workflow Modeling")


def demonstrate_workflow_patterns():
    """
    Demonstrate different workflow patterns for educational purposes.
    """
    print("\n📚 Workflow Pattern Demonstrations")
    print("-" * 40)
    
    # Sequential Pattern - implemented in main workflow
    print("🔗 Sequential Pattern:")
    print("   Task → Analysis → Planning → Validation → Output")
    print("   ✅ Demonstrated in main workflow above")
    print("   📋 Each step depends on the previous step's output")
    print("   🔄 Linear progression ensures completeness")
    
    # Parallel Pattern (preview for later lessons)
    print("\n⚡ Parallel Pattern (Preview):")
    print("   Task → [Analysis + Research + Validation] → Synthesis")
    print("   🔮 Future: Multiple agents working simultaneously")
    print("   📈 Benefits: Faster execution, specialized expertise")
    print("   ⚠️  Challenges: Coordination, conflict resolution")
    
    # Routing Pattern (preview for later lessons)
    print("\n🎯 Routing Pattern (Preview):")
    print("   Input → Classification → Route to Specialist → Output")
    print("   🔮 Future: Intelligent task categorization")
    print("   🎨 Benefits: Specialized handling, expertise matching")
    print("   📊 Use cases: Customer support, content moderation")
    
    # Feedback Loop Pattern (preview)
    print("\n🔄 Feedback Loop Pattern (Preview):")
    print("   Execute → Evaluate → Adjust → Re-execute")
    print("   🔮 Future: Iterative improvement workflows")
    print("   🎯 Benefits: Quality optimization, learning systems")
    print("   🔧 Use cases: ML training, process optimization")
    
    # Human-in-the-Loop Pattern (preview)
    print("\n👥 Human-in-the-Loop Pattern (Preview):")
    print("   Agent Work → Human Review → Agent Refinement → Final Output")
    print("   🔮 Future: Human-AI collaboration workflows")
    print("   ✅ Benefits: Quality assurance, expert validation")
    print("   🎪 Use cases: Content creation, critical decisions")
    
    print("\n🎓 Pattern Learning Summary:")
    print("   • Sequential: Foundation for reliable workflows")
    print("   • Parallel: Performance optimization strategy") 
    print("   • Routing: Specialization and efficiency")
    print("   • Feedback: Continuous improvement")
    print("   • Human-Loop: Quality and oversight")


if __name__ == "__main__":
    # Set up environment
    print("🚀 Starting Lesson 1: Agentic Workflow Analysis")
    
    # Check prerequisites
    try:
        from google.adk.agents import LlmAgent
        print("✅ ADK available")
    except ImportError:
        print("❌ ADK not available - using mock implementations")
    
    try:
        from google import genai
        print("✅ Google Gen AI available")
    except ImportError:
        print("❌ Google Gen AI not available - using mock implementations")
    
    # Run main workflow
    main()
    
    # Demonstrate additional patterns
    demonstrate_workflow_patterns()
    
    print("\n" + "="*50)
    print("📋 Lesson 1 Exercise Complete!")
    print("Check your implementation against the solution in ../solution/")