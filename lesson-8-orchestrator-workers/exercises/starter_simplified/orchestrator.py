"""
Task Orchestrator - Lesson 8 (Simplified)
Central coordination for orchestrator-workers pattern
"""

import asyncio
import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


class TaskOrchestrator:
    """Simple task orchestrator for learning core concepts."""
    
    def __init__(self, max_concurrent_tasks: int = 10, task_timeout: float = 60.0):
        self.max_concurrent_tasks = max_concurrent_tasks
        self.task_timeout = task_timeout
        self.active_tasks = {}
        
    async def create_execution_plan(self, tasks: List['Task']) -> Dict[str, Any]:
        """Create execution plan for tasks."""
        # Simple plan: group tasks into stages based on dependencies
        stages = []
        remaining_tasks = tasks.copy()
        completed_task_ids = set()
        
        while remaining_tasks:
            # Find tasks with no pending dependencies
            ready_tasks = []
            for task in remaining_tasks:
                if all(dep in completed_task_ids for dep in task.dependencies):
                    ready_tasks.append(task)
            
            if not ready_tasks:
                # No more tasks can be executed (circular dependency or missing deps)
                ready_tasks = remaining_tasks  # Force execution
            
            stages.append(ready_tasks)
            for task in ready_tasks:
                completed_task_ids.add(task.task_id)
                remaining_tasks.remove(task)
        
        return {'stages': stages, 'total_tasks': len(tasks)}
    
    def get_status(self) -> Dict[str, Any]:
        """Get orchestrator status."""
        return {
            'max_concurrent_tasks': self.max_concurrent_tasks,
            'active_tasks': len(self.active_tasks),
            'task_timeout': self.task_timeout
        }


class WorkerPool:
    """Simple worker pool for learning core concepts."""
    
    def __init__(self, max_workers: int = 8):
        self.max_workers = max_workers
        self.available_workers = []
        self.busy_workers = []
        self.all_workers = []
    
    def add_worker(self, worker):
        """Add worker to pool."""
        self.all_workers.append(worker)
        self.available_workers.append(worker)
    
    async def get_worker(self, worker_type: str = None):
        """Get available worker."""
        if worker_type:
            # Try to find worker of specific type
            for worker in self.available_workers:
                if hasattr(worker, 'worker_type') and worker.worker_type == worker_type:
                    self.available_workers.remove(worker)
                    self.busy_workers.append(worker)
                    return worker
        
        # Get any available worker
        if self.available_workers:
            worker = self.available_workers.pop(0)
            self.busy_workers.append(worker)
            return worker
        
        return None
    
    async def return_worker(self, worker):
        """Return worker to pool."""
        if worker in self.busy_workers:
            self.busy_workers.remove(worker)
            self.available_workers.append(worker)
    
    def get_worker_count(self) -> int:
        """Get total worker count."""
        return len(self.all_workers)
    
    def get_utilization(self) -> float:
        """Get worker utilization ratio."""
        if not self.all_workers:
            return 0.0
        return len(self.busy_workers) / len(self.all_workers)
    
    def remove_excess_worker(self):
        """Remove excess worker when scaling down."""
        if len(self.available_workers) > 1:
            worker = self.available_workers.pop()
            self.all_workers.remove(worker)
            return worker
        return None
    
    def get_status(self) -> Dict[str, Any]:
        """Get worker pool status."""
        return {
            'total_workers': len(self.all_workers),
            'available_workers': len(self.available_workers),
            'busy_workers': len(self.busy_workers),
            'utilization_percent': round(self.get_utilization() * 100, 1)
        }