"""
Orchestrator-Workers System - Lesson 8 (Simplified)
Advanced coordination patterns for large-scale agent deployments

Learning Focus:
- Orchestrator-worker architecture design
- Dynamic task delegation and load balancing
- Worker pool management and scaling
- Coordination and synchronization patterns

This simplified version focuses on core orchestration concepts
with practical examples perfect for learning the fundamentals.

🎯 Implementation Guide:
- Start with TODOs 1-3: Basic orchestrator setup
- Progress to TODOs 4-6: Worker management
- Complete TODOs 7-8: Advanced coordination
- Total: ~25 focused TODOs for effective learning
"""

import asyncio
import logging
import time
import random
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
import json

# Simplified imports - core orchestration components
from orchestrator import TaskOrchestrator, WorkerPool
from workers import BaseWorker, SpecializedWorker
from models import Task, WorkerStatus, OrchestrationResult

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class OrchestrationConfig:
    """Configuration for orchestrator-workers system."""
    max_workers: int = 8
    worker_types: List[str] = field(default_factory=lambda: ['general', 'processor', 'analyzer', 'validator'])
    task_timeout: float = 60.0
    scaling_threshold: float = 0.8  # Scale when utilization exceeds this


class OrchestratorWorkersSystem:
    """
    Simplified orchestrator-workers system for learning core concepts.
    
    This system demonstrates:
    1. Centralized task orchestration and coordination
    2. Dynamic worker pool management and scaling
    3. Intelligent task delegation and load balancing
    4. Advanced synchronization and result aggregation
    """
    
    def __init__(self, config: OrchestrationConfig):
        """Initialize the orchestrator-workers system."""
        self.config = config
        self.orchestrator = None
        self.worker_pool = None
        self.active_tasks = {}
        self.completed_tasks = []
        self.system_metrics = {
            'total_tasks': 0,
            'completed_tasks': 0,
            'failed_tasks': 0,
            'average_completion_time': 0.0,
            'worker_utilization': 0.0
        }
        
        # TODO 1: Initialize orchestration components
        self._setup_orchestration_system()
        
        logger.info(f"Orchestrator-Workers system initialized with {config.max_workers} max workers")
    
    def _setup_orchestration_system(self):
        """
        Set up the orchestration system components.
        
        TODO 1: Initialize orchestrator and worker pool
        """
        # TODO 1a: Create task orchestrator
        self.orchestrator = TaskOrchestrator(
            max_concurrent_tasks=self.config.max_workers * 2,
            task_timeout=self.config.task_timeout
        )
        
        # TODO 1b: Create worker pool with different worker types
        self.worker_pool = WorkerPool(max_workers=self.config.max_workers)
        
        # TODO 1c: Initialize workers of different types
        for worker_type in self.config.worker_types:
            worker_count = max(1, self.config.max_workers // len(self.config.worker_types))
            for i in range(worker_count):
                worker_id = f"{worker_type}_worker_{i+1}"
                worker = SpecializedWorker(worker_id, worker_type)
                self.worker_pool.add_worker(worker)
        
        logger.info(f"Initialized {self.worker_pool.get_worker_count()} workers across {len(self.config.worker_types)} types")
    
    async def orchestrate_tasks(self, tasks: List[Task]) -> List[OrchestrationResult]:
        """
        Main orchestration workflow for processing multiple tasks.
        
        TODO 2: Implement task orchestration pipeline
        """
        start_time = time.time()
        self.system_metrics['total_tasks'] += len(tasks)
        
        logger.info(f"Starting orchestration of {len(tasks)} tasks")
        
        try:
            # TODO 2a: Analyze and prioritize tasks
            prioritized_tasks = await self._analyze_and_prioritize_tasks(tasks)
            
            # TODO 2b: Create orchestration plan
            orchestration_plan = await self.orchestrator.create_execution_plan(prioritized_tasks)
            
            # TODO 2c: Execute tasks according to plan
            results = await self._execute_orchestration_plan(orchestration_plan)
            
            # TODO 2d: Aggregate and validate results
            final_results = await self._aggregate_results(results)
            
            # TODO 2e: Update system metrics
            completion_time = time.time() - start_time
            self._update_system_metrics(final_results, completion_time)
            
            return final_results
            
        except Exception as e:
            logger.error(f"Orchestration failed: {e}")
            raise
    
    async def _analyze_and_prioritize_tasks(self, tasks: List[Task]) -> List[Task]:
        """
        Analyze tasks and determine optimal execution order.
        
        TODO 3: Implement task analysis and prioritization
        """
        # TODO 3a: Analyze task dependencies
        dependency_graph = self._build_dependency_graph(tasks)
        
        # TODO 3b: Calculate task priorities based on multiple factors
        for task in tasks:
            priority_score = self._calculate_task_priority(task, dependency_graph)
            task.priority_score = priority_score
        
        # TODO 3c: Sort tasks by priority (highest first)
        prioritized_tasks = sorted(tasks, key=lambda t: t.priority_score, reverse=True)
        
        logger.info(f"Prioritized {len(tasks)} tasks based on dependencies and requirements")
        return prioritized_tasks
    
    def _build_dependency_graph(self, tasks: List[Task]) -> Dict[str, List[str]]:
        """
        Build dependency graph for task scheduling.
        
        TODO 4: Implement dependency graph construction
        """
        dependency_graph = {}
        
        # TODO 4a: Initialize graph for all tasks
        for task in tasks:
            dependency_graph[task.task_id] = []
        
        # TODO 4b: Add dependency relationships
        for task in tasks:
            for dependency_id in task.dependencies:
                if dependency_id in dependency_graph:
                    dependency_graph[task.task_id].append(dependency_id)
        
        return dependency_graph
    
    def _calculate_task_priority(self, task: Task, dependency_graph: Dict[str, List[str]]) -> float:
        """
        Calculate task priority score based on multiple factors.
        
        TODO 5: Implement priority calculation algorithm
        """
        priority_score = 0.0
        
        # TODO 5a: Base priority from task properties
        priority_score += task.base_priority * 10
        
        # TODO 5b: Urgency factor based on deadline
        if hasattr(task, 'deadline') and task.deadline:
            time_remaining = task.deadline - time.time()
            urgency_factor = max(0, 100 / max(1, time_remaining / 3600))  # Hours to deadline
            priority_score += urgency_factor
        
        # TODO 5c: Dependency factor (tasks with fewer dependencies get higher priority)
        dependency_count = len(dependency_graph.get(task.task_id, []))
        dependency_factor = max(0, 10 - dependency_count)
        priority_score += dependency_factor
        
        # TODO 5d: Resource requirement factor (lighter tasks get slight priority boost)
        if hasattr(task, 'estimated_duration'):
            duration_factor = max(0, 5 - (task.estimated_duration / 10))
            priority_score += duration_factor
        
        return priority_score
    
    async def _execute_orchestration_plan(self, orchestration_plan: Dict[str, Any]) -> List[OrchestrationResult]:
        """
        Execute the orchestration plan with worker coordination.
        
        TODO 6: Implement plan execution with worker coordination
        """
        execution_results = []
        
        # TODO 6a: Extract execution stages from plan
        execution_stages = orchestration_plan.get('stages', [])
        
        # TODO 6b: Execute stages sequentially (tasks within stages run in parallel)
        for stage_idx, stage in enumerate(execution_stages):
            logger.info(f"Executing stage {stage_idx + 1}/{len(execution_stages)} with {len(stage)} tasks")
            
            # TODO 6c: Execute tasks in current stage in parallel
            stage_tasks = [self._execute_single_task(task) for task in stage]
            stage_results = await asyncio.gather(*stage_tasks, return_exceptions=True)
            
            # TODO 6d: Process stage results
            for i, result in enumerate(stage_results):
                if isinstance(result, Exception):
                    # Handle failed task
                    failed_result = OrchestrationResult(
                        task_id=stage[i].task_id,
                        success=False,
                        result_data=None,
                        error_message=str(result),
                        execution_time=0.0,
                        worker_id='error'
                    )
                    execution_results.append(failed_result)
                else:
                    execution_results.append(result)
            
            # TODO 6e: Check if we need to scale workers
            await self._check_and_scale_workers()
        
        return execution_results
    
    async def _execute_single_task(self, task: Task) -> OrchestrationResult:
        """
        Execute a single task with worker assignment and monitoring.
        
        TODO 7: Implement single task execution with worker management
        """
        start_time = time.time()
        
        try:
            # TODO 7a: Find best available worker for task
            worker = await self._assign_worker_to_task(task)
            
            if not worker:
                raise RuntimeError("No available workers for task execution")
            
            # TODO 7b: Execute task with assigned worker
            self.active_tasks[task.task_id] = {'task': task, 'worker': worker, 'start_time': start_time}
            
            result_data = await worker.execute_task(task)
            
            # TODO 7c: Create successful result
            execution_time = time.time() - start_time
            result = OrchestrationResult(
                task_id=task.task_id,
                success=True,
                result_data=result_data,
                execution_time=execution_time,
                worker_id=worker.worker_id
            )
            
            # TODO 7d: Clean up and return worker to pool
            del self.active_tasks[task.task_id]
            await self.worker_pool.return_worker(worker)
            
            return result
            
        except Exception as e:
            # TODO 7e: Handle task execution failure
            execution_time = time.time() - start_time
            
            if task.task_id in self.active_tasks:
                worker = self.active_tasks[task.task_id]['worker']
                await self.worker_pool.return_worker(worker)
                del self.active_tasks[task.task_id]
            
            logger.error(f"Task {task.task_id} execution failed: {e}")
            
            return OrchestrationResult(
                task_id=task.task_id,
                success=False,
                result_data=None,
                error_message=str(e),
                execution_time=execution_time,
                worker_id='error'
            )
    
    async def _assign_worker_to_task(self, task: Task) -> Optional['BaseWorker']:
        """
        Assign the best available worker to a task.
        
        TODO 8: Implement intelligent worker assignment
        """
        # TODO 8a: Get preferred worker type for task
        preferred_worker_type = task.required_worker_type if hasattr(task, 'required_worker_type') else None
        
        # TODO 8b: Try to get worker of preferred type first
        if preferred_worker_type:
            worker = await self.worker_pool.get_worker(worker_type=preferred_worker_type)
            if worker:
                return worker
        
        # TODO 8c: Fallback to any available worker
        worker = await self.worker_pool.get_worker()
        
        # TODO 8d: If no workers available, wait briefly and retry
        if not worker:
            await asyncio.sleep(0.5)
            worker = await self.worker_pool.get_worker()
        
        return worker
    
    async def _check_and_scale_workers(self):
        """
        Check system load and scale workers if needed.
        
        TODO 9: Implement dynamic worker scaling
        """
        # TODO 9a: Calculate current utilization
        current_utilization = self.worker_pool.get_utilization()
        
        # TODO 9b: Check if scaling is needed
        if current_utilization > self.config.scaling_threshold:
            # TODO 9c: Scale up if utilization is high
            current_workers = self.worker_pool.get_worker_count()
            if current_workers < self.config.max_workers:
                new_worker_id = f"scaled_worker_{current_workers + 1}"
                new_worker = SpecializedWorker(new_worker_id, 'general')
                self.worker_pool.add_worker(new_worker)
                logger.info(f"Scaled up: Added worker {new_worker_id} (utilization: {current_utilization:.1%})")
        
        elif current_utilization < 0.3 and self.worker_pool.get_worker_count() > len(self.config.worker_types):
            # TODO 9d: Scale down if utilization is very low
            removed_worker = self.worker_pool.remove_excess_worker()
            if removed_worker:
                logger.info(f"Scaled down: Removed worker {removed_worker.worker_id} (utilization: {current_utilization:.1%})")
    
    async def _aggregate_results(self, results: List[OrchestrationResult]) -> List[OrchestrationResult]:
        """
        Aggregate and validate orchestration results.
        
        TODO 10: Implement result aggregation and validation
        """
        # TODO 10a: Validate all results
        validated_results = []
        
        for result in results:
            # TODO 10b: Perform result validation
            is_valid = await self._validate_result(result)
            result.validated = is_valid
            validated_results.append(result)
        
        # TODO 10c: Sort results by task completion order
        validated_results.sort(key=lambda r: r.execution_time)
        
        # TODO 10d: Record completed tasks
        self.completed_tasks.extend(validated_results)
        
        return validated_results
    
    async def _validate_result(self, result: OrchestrationResult) -> bool:
        """
        Validate a single orchestration result.
        
        TODO 11: Implement result validation
        """
        # TODO 11a: Check basic result validity
        if not result.success:
            return False
        
        # TODO 11b: Check if result data exists and is reasonable
        if result.result_data is None:
            return False
        
        # TODO 11c: Check execution time reasonableness
        if result.execution_time < 0 or result.execution_time > 300:  # Max 5 minutes
            return False
        
        return True
    
    def _update_system_metrics(self, results: List[OrchestrationResult], completion_time: float):
        """
        Update system performance metrics.
        
        TODO 12: Implement metrics update
        """
        # TODO 12a: Count successful and failed tasks
        successful_tasks = sum(1 for r in results if r.success)
        failed_tasks = len(results) - successful_tasks
        
        self.system_metrics['completed_tasks'] += successful_tasks
        self.system_metrics['failed_tasks'] += failed_tasks
        
        # TODO 12b: Update average completion time
        if successful_tasks > 0:
            total_execution_time = sum(r.execution_time for r in results if r.success)
            avg_time = total_execution_time / successful_tasks
            
            # Moving average with previous data
            prev_avg = self.system_metrics['average_completion_time']
            total_completed = self.system_metrics['completed_tasks']
            
            if total_completed > successful_tasks:
                # Update moving average
                weight = successful_tasks / total_completed
                self.system_metrics['average_completion_time'] = (prev_avg * (1 - weight)) + (avg_time * weight)
            else:
                self.system_metrics['average_completion_time'] = avg_time
        
        # TODO 12c: Update worker utilization
        self.system_metrics['worker_utilization'] = self.worker_pool.get_utilization()
    
    async def orchestrate_pipeline(self, data_items: List[Any], 
                                  pipeline_stages: List[str]) -> List[OrchestrationResult]:
        """
        Orchestrate a multi-stage pipeline with worker coordination.
        
        TODO 13: Implement pipeline orchestration
        """
        logger.info(f"Starting pipeline orchestration: {len(pipeline_stages)} stages, {len(data_items)} items")
        
        current_data = data_items
        all_results = []
        
        # TODO 13a: Execute each pipeline stage
        for stage_idx, stage_name in enumerate(pipeline_stages):
            logger.info(f"Executing pipeline stage {stage_idx + 1}: {stage_name}")
            
            # TODO 13b: Create tasks for current stage
            stage_tasks = []
            for i, data_item in enumerate(current_data):
                task = Task(
                    task_id=f"{stage_name}_task_{i}",
                    task_type=stage_name,
                    task_data=data_item,
                    base_priority=1.0
                )
                stage_tasks.append(task)
            
            # TODO 13c: Execute stage tasks
            stage_results = await self.orchestrate_tasks(stage_tasks)
            all_results.extend(stage_results)
            
            # TODO 13d: Prepare data for next stage
            successful_results = [r for r in stage_results if r.success]
            current_data = [r.result_data for r in successful_results]
            
            if not current_data and stage_idx < len(pipeline_stages) - 1:
                logger.warning(f"No data remaining after stage {stage_name}")
                break
        
        return all_results
    
    def get_system_status(self) -> Dict[str, Any]:
        """
        Get comprehensive system status and metrics.
        
        TODO 14: Implement system status reporting
        """
        # TODO 14a: Get worker pool status
        worker_status = self.worker_pool.get_status()
        
        # TODO 14b: Get orchestrator status
        orchestrator_status = self.orchestrator.get_status()
        
        # TODO 14c: Calculate performance metrics
        total_tasks = self.system_metrics['total_tasks']
        success_rate = 0.0
        if total_tasks > 0:
            success_rate = (self.system_metrics['completed_tasks'] / total_tasks) * 100
        
        return {
            'system_metrics': {
                'total_tasks_processed': total_tasks,
                'completed_tasks': self.system_metrics['completed_tasks'],
                'failed_tasks': self.system_metrics['failed_tasks'],
                'success_rate_percent': round(success_rate, 1),
                'average_completion_time': round(self.system_metrics['average_completion_time'], 2),
                'current_worker_utilization': round(self.system_metrics['worker_utilization'] * 100, 1)
            },
            'worker_pool_status': worker_status,
            'orchestrator_status': orchestrator_status,
            'active_tasks': len(self.active_tasks),
            'completed_tasks_history': len(self.completed_tasks)
        }


async def main():
    """
    Demo of orchestrator-workers system.
    
    TODO 15: Create educational demo showcasing orchestration patterns
    """
    print("🚀 Orchestrator-Workers System Demo")
    print("=" * 50)
    
    # TODO 15a: Initialize system
    config = OrchestrationConfig(max_workers=6, worker_types=['processor', 'analyzer', 'validator'])
    system = OrchestratorWorkersSystem(config)
    
    # TODO 15b: Create sample tasks with dependencies
    sample_tasks = [
        Task(f"task_{i:03d}", 'processing', {'data': f'sample_data_{i}', 'complexity': random.uniform(0.1, 1.0)})
        for i in range(15)
    ]
    
    # Add some dependencies
    sample_tasks[5].dependencies = ['task_001', 'task_002']
    sample_tasks[10].dependencies = ['task_005']
    sample_tasks[12].dependencies = ['task_008', 'task_009', 'task_010']
    
    # TODO 15c: Demonstrate task orchestration
    print(f"\n📋 Task Orchestration ({len(sample_tasks)} tasks):")
    start_time = time.time()
    results = await system.orchestrate_tasks(sample_tasks)
    orchestration_time = time.time() - start_time
    
    successful_results = [r for r in results if r.success]
    print(f"  Completed: {len(successful_results)}/{len(results)} tasks")
    print(f"  Orchestration Time: {orchestration_time:.2f}s")
    print(f"  Average Task Time: {sum(r.execution_time for r in successful_results)/len(successful_results):.2f}s")
    
    # TODO 15d: Demonstrate pipeline orchestration
    print(f"\n🔄 Pipeline Orchestration:")
    pipeline_data = [{'item_id': f'item_{i}', 'value': random.randint(1, 100)} for i in range(8)]
    pipeline_stages = ['process', 'analyze', 'validate']
    
    pipeline_results = await system.orchestrate_pipeline(pipeline_data, pipeline_stages)
    pipeline_successful = [r for r in pipeline_results if r.success]
    print(f"  Pipeline Stages: {len(pipeline_stages)}")
    print(f"  Total Tasks Executed: {len(pipeline_results)}")
    print(f"  Successful Tasks: {len(pipeline_successful)}")
    
    # TODO 15e: Show system status
    print(f"\n📊 System Status:")
    status = system.get_system_status()
    for category, metrics in status.items():
        if isinstance(metrics, dict):
            print(f"  {category}:")
            for key, value in metrics.items():
                print(f"    {key}: {value}")
        else:
            print(f"  {category}: {metrics}")
    
    print("\n✅ Demo Complete!")


if __name__ == "__main__":
    asyncio.run(main())