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
        
        self._setup_orchestration_system()
        
        logger.info(f"Orchestrator-Workers system initialized with {config.max_workers} max workers")
    
    def _setup_orchestration_system(self):
        """
        Set up the orchestration system components.
        
        """
        self.orchestrator = TaskOrchestrator(
            max_concurrent_tasks=self.config.max_workers * 2,
            task_timeout=self.config.task_timeout
        )
        
        self.worker_pool = WorkerPool(max_workers=self.config.max_workers)
        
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
        
        """
        start_time = time.time()
        self.system_metrics['total_tasks'] += len(tasks)
        
        logger.info(f"Starting orchestration of {len(tasks)} tasks")
        
        try:
            prioritized_tasks = await self._analyze_and_prioritize_tasks(tasks)
            
            orchestration_plan = await self.orchestrator.create_execution_plan(prioritized_tasks)
            
            results = await self._execute_orchestration_plan(orchestration_plan)
            
            final_results = await self._aggregate_results(results)
            
            completion_time = time.time() - start_time
            self._update_system_metrics(final_results, completion_time)
            
            return final_results
            
        except Exception as e:
            logger.error(f"Orchestration failed: {e}")
            raise
    
    async def _analyze_and_prioritize_tasks(self, tasks: List[Task]) -> List[Task]:
        """
        Analyze tasks and determine optimal execution order.
        
        """
        dependency_graph = self._build_dependency_graph(tasks)
        
        for task in tasks:
            priority_score = self._calculate_task_priority(task, dependency_graph)
            task.priority_score = priority_score
        
        prioritized_tasks = sorted(tasks, key=lambda t: t.priority_score, reverse=True)
        
        logger.info(f"Prioritized {len(tasks)} tasks based on dependencies and requirements")
        return prioritized_tasks
    
    def _build_dependency_graph(self, tasks: List[Task]) -> Dict[str, List[str]]:
        """
        Build dependency graph for task scheduling.
        
        """
        dependency_graph = {}
        
        for task in tasks:
            dependency_graph[task.task_id] = []
        
        for task in tasks:
            for dependency_id in task.dependencies:
                if dependency_id in dependency_graph:
                    dependency_graph[task.task_id].append(dependency_id)
        
        return dependency_graph
    
    def _calculate_task_priority(self, task: Task, dependency_graph: Dict[str, List[str]]) -> float:
        """
        Calculate task priority score based on multiple factors.
        
        """
        priority_score = 0.0
        
        priority_score += task.base_priority * 10
        
        if hasattr(task, 'deadline') and task.deadline:
            time_remaining = task.deadline - time.time()
            urgency_factor = max(0, 100 / max(1, time_remaining / 3600))  # Hours to deadline
            priority_score += urgency_factor
        
        dependency_count = len(dependency_graph.get(task.task_id, []))
        dependency_factor = max(0, 10 - dependency_count)
        priority_score += dependency_factor
        
        if hasattr(task, 'estimated_duration'):
            duration_factor = max(0, 5 - (task.estimated_duration / 10))
            priority_score += duration_factor
        
        return priority_score
    
    async def _execute_orchestration_plan(self, orchestration_plan: Dict[str, Any]) -> List[OrchestrationResult]:
        """
        Execute the orchestration plan with worker coordination.
        
        """
        execution_results = []
        
        execution_stages = orchestration_plan.get('stages', [])
        
        for stage_idx, stage in enumerate(execution_stages):
            logger.info(f"Executing stage {stage_idx + 1}/{len(execution_stages)} with {len(stage)} tasks")
            
            stage_tasks = [self._execute_single_task(task) for task in stage]
            stage_results = await asyncio.gather(*stage_tasks, return_exceptions=True)
            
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
            
            await self._check_and_scale_workers()
        
        return execution_results
    
    async def _execute_single_task(self, task: Task) -> OrchestrationResult:
        """
        Execute a single task with worker assignment and monitoring.
        
        """
        start_time = time.time()
        
        try:
            worker = await self._assign_worker_to_task(task)
            
            if not worker:
                raise RuntimeError("No available workers for task execution")
            
            self.active_tasks[task.task_id] = {'task': task, 'worker': worker, 'start_time': start_time}
            
            result_data = await worker.execute_task(task)
            
            execution_time = time.time() - start_time
            result = OrchestrationResult(
                task_id=task.task_id,
                success=True,
                result_data=result_data,
                execution_time=execution_time,
                worker_id=worker.worker_id
            )
            
            del self.active_tasks[task.task_id]
            await self.worker_pool.return_worker(worker)
            
            return result
            
        except Exception as e:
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
        
        """
        preferred_worker_type = task.required_worker_type if hasattr(task, 'required_worker_type') else None
        
        if preferred_worker_type:
            worker = await self.worker_pool.get_worker(worker_type=preferred_worker_type)
            if worker:
                return worker
        
        worker = await self.worker_pool.get_worker()
        
        if not worker:
            await asyncio.sleep(0.5)
            worker = await self.worker_pool.get_worker()
        
        return worker
    
    async def _check_and_scale_workers(self):
        """
        Check system load and scale workers if needed.
        
        """
        current_utilization = self.worker_pool.get_utilization()
        
        if current_utilization > self.config.scaling_threshold:
            current_workers = self.worker_pool.get_worker_count()
            if current_workers < self.config.max_workers:
                new_worker_id = f"scaled_worker_{current_workers + 1}"
                new_worker = SpecializedWorker(new_worker_id, 'general')
                self.worker_pool.add_worker(new_worker)
                logger.info(f"Scaled up: Added worker {new_worker_id} (utilization: {current_utilization:.1%})")
        
        elif current_utilization < 0.3 and self.worker_pool.get_worker_count() > len(self.config.worker_types):
            removed_worker = self.worker_pool.remove_excess_worker()
            if removed_worker:
                logger.info(f"Scaled down: Removed worker {removed_worker.worker_id} (utilization: {current_utilization:.1%})")
    
    async def _aggregate_results(self, results: List[OrchestrationResult]) -> List[OrchestrationResult]:
        """
        Aggregate and validate orchestration results.
        
        """
        validated_results = []
        
        for result in results:
            is_valid = await self._validate_result(result)
            result.validated = is_valid
            validated_results.append(result)
        
        validated_results.sort(key=lambda r: r.execution_time)
        
        self.completed_tasks.extend(validated_results)
        
        return validated_results
    
    async def _validate_result(self, result: OrchestrationResult) -> bool:
        """
        Validate a single orchestration result.
        
        """
        if not result.success:
            return False
        
        if result.result_data is None:
            return False
        
        if result.execution_time < 0 or result.execution_time > 300:  # Max 5 minutes
            return False
        
        return True
    
    def _update_system_metrics(self, results: List[OrchestrationResult], completion_time: float):
        """
        Update system performance metrics.
        
        """
        successful_tasks = sum(1 for r in results if r.success)
        failed_tasks = len(results) - successful_tasks
        
        self.system_metrics['completed_tasks'] += successful_tasks
        self.system_metrics['failed_tasks'] += failed_tasks
        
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
        
        self.system_metrics['worker_utilization'] = self.worker_pool.get_utilization()
    
    async def orchestrate_pipeline(self, data_items: List[Any], 
                                  pipeline_stages: List[str]) -> List[OrchestrationResult]:
        """
        Orchestrate a multi-stage pipeline with worker coordination.
        
        """
        logger.info(f"Starting pipeline orchestration: {len(pipeline_stages)} stages, {len(data_items)} items")
        
        current_data = data_items
        all_results = []
        
        for stage_idx, stage_name in enumerate(pipeline_stages):
            logger.info(f"Executing pipeline stage {stage_idx + 1}: {stage_name}")
            
            stage_tasks = []
            for i, data_item in enumerate(current_data):
                task = Task(
                    task_id=f"{stage_name}_task_{i}",
                    task_type=stage_name,
                    task_data=data_item,
                    base_priority=1.0
                )
                stage_tasks.append(task)
            
            stage_results = await self.orchestrate_tasks(stage_tasks)
            all_results.extend(stage_results)
            
            successful_results = [r for r in stage_results if r.success]
            current_data = [r.result_data for r in successful_results]
            
            if not current_data and stage_idx < len(pipeline_stages) - 1:
                logger.warning(f"No data remaining after stage {stage_name}")
                break
        
        return all_results
    
    def get_system_status(self) -> Dict[str, Any]:
        """
        Get comprehensive system status and metrics.
        
        """
        worker_status = self.worker_pool.get_status()
        
        orchestrator_status = self.orchestrator.get_status()
        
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
    
    """
    print("🚀 Orchestrator-Workers System Demo")
    print("=" * 50)
    
    config = OrchestrationConfig(max_workers=6, worker_types=['processor', 'analyzer', 'validator'])
    system = OrchestratorWorkersSystem(config)
    
    sample_tasks = [
        Task(f"task_{i:03d}", 'processing', {'data': f'sample_data_{i}', 'complexity': random.uniform(0.1, 1.0)})
        for i in range(15)
    ]
    
    # Add some dependencies
    sample_tasks[5].dependencies = ['task_001', 'task_002']
    sample_tasks[10].dependencies = ['task_005']
    sample_tasks[12].dependencies = ['task_008', 'task_009', 'task_010']
    
    print(f"\n📋 Task Orchestration ({len(sample_tasks)} tasks):")
    start_time = time.time()
    results = await system.orchestrate_tasks(sample_tasks)
    orchestration_time = time.time() - start_time
    
    successful_results = [r for r in results if r.success]
    print(f"  Completed: {len(successful_results)}/{len(results)} tasks")
    print(f"  Orchestration Time: {orchestration_time:.2f}s")
    print(f"  Average Task Time: {sum(r.execution_time for r in successful_results)/len(successful_results):.2f}s")
    
    print(f"\n🔄 Pipeline Orchestration:")
    pipeline_data = [{'item_id': f'item_{i}', 'value': random.randint(1, 100)} for i in range(8)]
    pipeline_stages = ['process', 'analyze', 'validate']
    
    pipeline_results = await system.orchestrate_pipeline(pipeline_data, pipeline_stages)
    pipeline_successful = [r for r in pipeline_results if r.success]
    print(f"  Pipeline Stages: {len(pipeline_stages)}")
    print(f"  Total Tasks Executed: {len(pipeline_results)}")
    print(f"  Successful Tasks: {len(pipeline_successful)}")
    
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