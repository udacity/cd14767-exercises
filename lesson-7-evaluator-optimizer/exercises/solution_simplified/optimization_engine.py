"""
Optimization Engine - Lesson 7 (Simplified)
Parameter optimization and strategy improvement algorithms

Learning Focus:
- Parameter tuning algorithms
- Strategy optimization techniques
- Automated improvement suggestions
- Performance-based optimization
"""

import asyncio
import random
import statistics
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
import logging

from models import EvaluationResult

logger = logging.getLogger(__name__)


class ParameterOptimizer:
    """
    Parameter optimizer for automatic system tuning.
    
    This optimizer demonstrates:
    1. Parameter space exploration
    2. Gradient-based optimization
    3. Random search algorithms
    4. Performance-guided parameter adjustment
    """
    
    def __init__(self):
        """Initialize parameter optimizer."""
        self.optimization_history = []
        self.parameter_ranges = {
            'processing_speed': (0.5, 3.0),
            'quality_threshold': (0.5, 0.95),
            'batch_size': (5, 50),
            'timeout_seconds': (10.0, 120.0),
            'retry_attempts': (1, 10)
        }
        logger.info("Parameter optimizer initialized")
    
    async def suggest_optimizations(self, evaluation_result: EvaluationResult, 
                                   current_parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generate parameter optimization suggestions.
        
        """
        suggestions = []
        
        bottlenecks = self._identify_bottlenecks(evaluation_result)
        
        for bottleneck in bottlenecks:
            suggestion = await self._create_optimization_suggestion(
                bottleneck, current_parameters, evaluation_result
            )
            if suggestion:
                suggestions.append(suggestion)
        
        if len(suggestions) < 3:
            random_suggestions = self._generate_random_suggestions(current_parameters, 3 - len(suggestions))
            suggestions.extend(random_suggestions)
        
        ranked_suggestions = self._rank_suggestions(suggestions, evaluation_result)
        
        return ranked_suggestions
    
    def _identify_bottlenecks(self, evaluation_result: EvaluationResult) -> List[str]:
        """
        Identify performance bottlenecks from evaluation results.
        
        """
        bottlenecks = []
        threshold = 0.7  # Metrics below this are considered bottlenecks
        
        for metric, value in evaluation_result.quality_metrics.items():
            if value < threshold:
                bottlenecks.append(f"quality_{metric}")
        
        for metric, value in evaluation_result.performance_metrics.items():
            if value < threshold:
                bottlenecks.append(f"performance_{metric}")
        
        if evaluation_result.overall_score < threshold:
            bottlenecks.append("overall_performance")
        
        return bottlenecks
    
    async def _create_optimization_suggestion(self, bottleneck: str, 
                                            current_parameters: Dict[str, Any],
                                            evaluation_result: EvaluationResult) -> Optional[Dict[str, Any]]:
        """
        Create optimization suggestion for specific bottleneck.
        
        """
        suggestion = None
        
        if bottleneck.startswith("quality_"):
            suggestion = self._optimize_for_quality(bottleneck, current_parameters)
        
        elif bottleneck.startswith("performance_"):
            suggestion = self._optimize_for_performance(bottleneck, current_parameters)
        
        elif bottleneck == "overall_performance":
            suggestion = self._optimize_overall(current_parameters, evaluation_result)
        
        return suggestion
    
    def _optimize_for_quality(self, quality_bottleneck: str, 
                             current_parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create optimization suggestions for quality improvements.
        
        """
        new_parameters = current_parameters.copy()
        
        if "accuracy" in quality_bottleneck:
            # Improve accuracy by increasing quality threshold and reducing speed
            new_parameters['quality_threshold'] = min(0.95, current_parameters.get('quality_threshold', 0.8) + 0.05)
            new_parameters['processing_speed'] = max(0.5, current_parameters.get('processing_speed', 1.0) * 0.9)
            method = "accuracy_improvement"
        
        elif "completeness" in quality_bottleneck:
            # Improve completeness by increasing timeout and retry attempts
            new_parameters['timeout_seconds'] = min(120.0, current_parameters.get('timeout_seconds', 30.0) * 1.2)
            new_parameters['retry_attempts'] = min(10, current_parameters.get('retry_attempts', 3) + 1)
            method = "completeness_improvement"
        
        elif "consistency" in quality_bottleneck:
            # Improve consistency by optimizing batch size
            current_batch_size = current_parameters.get('batch_size', 10)
            optimal_batch_size = 15
            if current_batch_size < optimal_batch_size:
                new_parameters['batch_size'] = min(50, current_batch_size + 2)
            else:
                new_parameters['batch_size'] = max(5, current_batch_size - 2)
            method = "consistency_improvement"
        
        else:
            # General quality improvement
            new_parameters['quality_threshold'] = min(0.95, current_parameters.get('quality_threshold', 0.8) + 0.03)
            method = "general_quality_improvement"
        
        return {
            'parameters': new_parameters,
            'method': method,
            'expected_improvement': 0.05,
            'target_metric': quality_bottleneck
        }
    
    def _optimize_for_performance(self, performance_bottleneck: str, 
                                 current_parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create optimization suggestions for performance improvements.
        
        """
        new_parameters = current_parameters.copy()
        
        if "speed" in performance_bottleneck:
            # Improve speed by increasing processing speed and optimizing batch size
            new_parameters['processing_speed'] = min(3.0, current_parameters.get('processing_speed', 1.0) * 1.2)
            # Optimize batch size for speed
            current_batch_size = current_parameters.get('batch_size', 10)
            if current_batch_size < 20:
                new_parameters['batch_size'] = min(50, current_batch_size + 5)
            method = "speed_improvement"
        
        elif "efficiency" in performance_bottleneck:
            # Improve efficiency by balancing speed and batch size
            current_speed = current_parameters.get('processing_speed', 1.0)
            target_speed = 1.5  # Optimal efficiency speed
            new_parameters['processing_speed'] = current_speed + (target_speed - current_speed) * 0.3
            
            # Move batch size toward optimal
            current_batch_size = current_parameters.get('batch_size', 10)
            optimal_batch_size = 15
            adjustment = (optimal_batch_size - current_batch_size) * 0.5
            new_parameters['batch_size'] = max(5, min(50, current_batch_size + adjustment))
            method = "efficiency_improvement"
        
        elif "resource_usage" in performance_bottleneck:
            # Improve resource usage by reducing speed and optimizing timeout
            new_parameters['processing_speed'] = max(0.5, current_parameters.get('processing_speed', 1.0) * 0.8)
            new_parameters['timeout_seconds'] = max(10.0, current_parameters.get('timeout_seconds', 30.0) * 0.9)
            method = "resource_optimization"
        
        elif "throughput" in performance_bottleneck:
            # Improve throughput by increasing batch size and optimizing speed
            new_parameters['batch_size'] = min(50, current_parameters.get('batch_size', 10) + 3)
            new_parameters['processing_speed'] = min(3.0, current_parameters.get('processing_speed', 1.0) * 1.1)
            method = "throughput_improvement"
        
        else:
            # General performance improvement
            new_parameters['processing_speed'] = min(3.0, current_parameters.get('processing_speed', 1.0) * 1.1)
            method = "general_performance_improvement"
        
        return {
            'parameters': new_parameters,
            'method': method,
            'expected_improvement': 0.08,
            'target_metric': performance_bottleneck
        }
    
    def _optimize_overall(self, current_parameters: Dict[str, Any], 
                         evaluation_result: EvaluationResult) -> Dict[str, Any]:
        """
        Create optimization suggestion for overall performance improvement.
        
        """
        new_parameters = current_parameters.copy()
        
        quality_avg = statistics.mean(evaluation_result.quality_metrics.values())
        performance_avg = statistics.mean(evaluation_result.performance_metrics.values())
        
        if quality_avg < performance_avg:
            # Focus on quality
            new_parameters['quality_threshold'] = min(0.95, current_parameters.get('quality_threshold', 0.8) + 0.04)
            new_parameters['retry_attempts'] = min(10, current_parameters.get('retry_attempts', 3) + 1)
            method = "quality_focused_overall"
        else:
            # Focus on performance
            new_parameters['processing_speed'] = min(3.0, current_parameters.get('processing_speed', 1.0) * 1.15)
            # Optimize batch size
            current_batch_size = current_parameters.get('batch_size', 10)
            optimal_batch_size = 15
            if abs(current_batch_size - optimal_batch_size) > 5:
                adjustment = 3 if current_batch_size < optimal_batch_size else -3
                new_parameters['batch_size'] = max(5, min(50, current_batch_size + adjustment))
            method = "performance_focused_overall"
        
        return {
            'parameters': new_parameters,
            'method': method,
            'expected_improvement': 0.06,
            'target_metric': 'overall_score'
        }
    
    def _generate_random_suggestions(self, current_parameters: Dict[str, Any], 
                                   count: int) -> List[Dict[str, Any]]:
        """
        Generate random parameter suggestions for exploration.
        
        """
        suggestions = []
        
        for i in range(count):
            new_parameters = current_parameters.copy()
            
            parameters_to_modify = random.sample(list(self.parameter_ranges.keys()), 
                                               random.randint(1, 2))
            
            for param in parameters_to_modify:
                if param in new_parameters:
                    current_value = new_parameters[param]
                    min_val, max_val = self.parameter_ranges[param]
                    
                    if isinstance(current_value, int):
                        variation = random.randint(int(min_val), int(max_val))
                    else:
                        variation = random.uniform(min_val, max_val)
                    
                    new_parameters[param] = variation
            
            suggestion = {
                'parameters': new_parameters,
                'method': f"random_exploration_{i+1}",
                'expected_improvement': random.uniform(0.01, 0.04),
                'target_metric': 'exploration'
            }
            
            suggestions.append(suggestion)
        
        return suggestions
    
    def _rank_suggestions(self, suggestions: List[Dict[str, Any]], 
                         evaluation_result: EvaluationResult) -> List[Dict[str, Any]]:
        """
        Rank optimization suggestions by expected effectiveness.
        
        """
        for suggestion in suggestions:
            ranking_score = 0.0
            
            expected_improvement = suggestion.get('expected_improvement', 0.0)
            ranking_score += expected_improvement * 10
            
            target_metric = suggestion.get('target_metric', '')
            if target_metric.startswith('quality_'):
                metric_name = target_metric.replace('quality_', '')
                current_value = evaluation_result.quality_metrics.get(metric_name, 0.5)
                ranking_score += (1.0 - current_value) * 5  # Higher bonus for lower current values
            elif target_metric.startswith('performance_'):
                metric_name = target_metric.replace('performance_', '')
                current_value = evaluation_result.performance_metrics.get(metric_name, 0.5)
                ranking_score += (1.0 - current_value) * 5
            
            if suggestion['method'].startswith('random_'):
                ranking_score *= 0.5
            
            suggestion['ranking_score'] = ranking_score
        
        ranked_suggestions = sorted(suggestions, key=lambda x: x['ranking_score'], reverse=True)
        
        return ranked_suggestions


class StrategyOptimizer:
    """
    Strategy optimizer for high-level approach optimization.
    
    """
    
    def __init__(self):
        """Initialize strategy optimizer."""
        self.strategy_library = {
            'speed_focused': {
                'processing_speed': 2.5,
                'quality_threshold': 0.7,
                'batch_size': 25,
                'timeout_seconds': 20.0
            },
            'quality_focused': {
                'processing_speed': 1.0,
                'quality_threshold': 0.9,
                'batch_size': 10,
                'timeout_seconds': 60.0,
                'retry_attempts': 5
            },
            'balanced': {
                'processing_speed': 1.5,
                'quality_threshold': 0.8,
                'batch_size': 15,
                'timeout_seconds': 30.0,
                'retry_attempts': 3
            },
            'resource_efficient': {
                'processing_speed': 1.2,
                'quality_threshold': 0.75,
                'batch_size': 20,
                'timeout_seconds': 25.0,
                'retry_attempts': 2
            }
        }
        self.strategy_performance = {}
        logger.info("Strategy optimizer initialized")
    
    async def suggest_strategy_optimizations(self, evaluation_result: EvaluationResult, 
                                           current_parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Suggest strategy-level optimizations.
        
        """
        suggestions = []
        
        current_strategy = self._identify_current_strategy(current_parameters)
        
        for strategy_name, strategy_params in self.strategy_library.items():
            if strategy_name != current_strategy:
                suggestion = self._create_strategy_suggestion(
                    strategy_name, strategy_params, evaluation_result
                )
                suggestions.append(suggestion)
        
        hybrid_suggestions = self._create_hybrid_strategies(current_parameters, evaluation_result)
        suggestions.extend(hybrid_suggestions)
        
        ranked_suggestions = self._rank_strategy_suggestions(suggestions, evaluation_result)
        
        return ranked_suggestions[:3]  # Return top 3 strategy suggestions
    
    def _identify_current_strategy(self, parameters: Dict[str, Any]) -> str:
        """
        Identify which strategy the current parameters most closely match.
        
        """
        best_match = "unknown"
        best_similarity = 0.0
        
        for strategy_name, strategy_params in self.strategy_library.items():
            similarity = self._calculate_parameter_similarity(parameters, strategy_params)
            
            if similarity > best_similarity:
                best_similarity = similarity
                best_match = strategy_name
        
        return best_match if best_similarity > 0.6 else "custom"
    
    def _calculate_parameter_similarity(self, params1: Dict[str, Any], 
                                      params2: Dict[str, Any]) -> float:
        """
        Calculate similarity between two parameter sets.
        
        """
        common_params = set(params1.keys()) & set(params2.keys())
        
        if not common_params:
            return 0.0
        
        similarities = []
        
        for param in common_params:
            val1 = params1[param]
            val2 = params2[param]
            
            # Normalize based on parameter ranges
            if param in ['processing_speed']:
                max_diff = 2.5
            elif param in ['quality_threshold']:
                max_diff = 0.5
            elif param in ['batch_size']:
                max_diff = 45
            elif param in ['timeout_seconds']:
                max_diff = 110
            elif param in ['retry_attempts']:
                max_diff = 9
            else:
                max_diff = 1.0
            
            # Calculate normalized similarity
            diff = abs(val1 - val2)
            similarity = max(0.0, 1.0 - (diff / max_diff))
            similarities.append(similarity)
        
        return statistics.mean(similarities)
    
    def _create_strategy_suggestion(self, strategy_name: str, strategy_params: Dict[str, Any], 
                                  evaluation_result: EvaluationResult) -> Dict[str, Any]:
        """
        Create a strategy optimization suggestion.
        
        """
        expected_improvement = 0.0
        
        if strategy_name == 'speed_focused':
            # Expect improvement in performance metrics
            current_speed = evaluation_result.performance_metrics.get('speed', 0.5)
            expected_improvement = max(0.0, 0.8 - current_speed) * 0.7
        elif strategy_name == 'quality_focused':
            # Expect improvement in quality metrics
            current_quality = statistics.mean(evaluation_result.quality_metrics.values())
            expected_improvement = max(0.0, 0.9 - current_quality) * 0.6
        elif strategy_name == 'balanced':
            # Expect moderate improvement across all metrics
            expected_improvement = 0.05
        elif strategy_name == 'resource_efficient':
            # Expect improvement in resource usage
            current_resource = evaluation_result.performance_metrics.get('resource_usage', 0.5)
            expected_improvement = max(0.0, 0.85 - current_resource) * 0.5
        
        return {
            'strategy_name': strategy_name,
            'parameters': strategy_params.copy(),
            'method': f"strategy_switch_to_{strategy_name}",
            'expected_improvement': expected_improvement,
            'target_focus': self._get_strategy_focus(strategy_name)
        }
    
    def _create_hybrid_strategies(self, current_parameters: Dict[str, Any], 
                                evaluation_result: EvaluationResult) -> List[Dict[str, Any]]:
        """
        Create hybrid strategy suggestions.
        
        """
        hybrid_suggestions = []
        
        quality_avg = statistics.mean(evaluation_result.quality_metrics.values())
        performance_avg = statistics.mean(evaluation_result.performance_metrics.values())
        
        if quality_avg < 0.7:
            # Hybrid: Quality + Balanced
            hybrid_params = {
                'processing_speed': 1.2,  # Between quality and balanced
                'quality_threshold': 0.85,  # High quality
                'batch_size': 12,  # Smaller for quality
                'timeout_seconds': 45.0,  # Longer for quality
                'retry_attempts': 4
            }
            hybrid_name = "quality_balanced_hybrid"
        else:
            # Hybrid: Speed + Efficient
            hybrid_params = {
                'processing_speed': 2.0,  # High speed
                'quality_threshold': 0.75,  # Reasonable quality
                'batch_size': 22,  # Larger for efficiency
                'timeout_seconds': 22.0,  # Shorter for speed
                'retry_attempts': 2
            }
            hybrid_name = "speed_efficient_hybrid"
        
        expected_improvement = 0.04  # Moderate improvement expected
        
        hybrid_suggestion = {
            'strategy_name': hybrid_name,
            'parameters': hybrid_params,
            'method': f"hybrid_strategy_{hybrid_name}",
            'expected_improvement': expected_improvement,
            'target_focus': 'hybrid_optimization'
        }
        
        hybrid_suggestions.append(hybrid_suggestion)
        return hybrid_suggestions
    
    def _rank_strategy_suggestions(self, suggestions: List[Dict[str, Any]], 
                                  evaluation_result: EvaluationResult) -> List[Dict[str, Any]]:
        """
        Rank strategy suggestions by potential effectiveness.
        
        """
        for suggestion in suggestions:
            ranking_score = 0.0
            
            expected_improvement = suggestion.get('expected_improvement', 0.0)
            ranking_score += expected_improvement * 15
            
            target_focus = suggestion.get('target_focus', '')
            if target_focus == 'quality' and statistics.mean(evaluation_result.quality_metrics.values()) < 0.7:
                ranking_score += 3.0
            elif target_focus == 'performance' and statistics.mean(evaluation_result.performance_metrics.values()) < 0.7:
                ranking_score += 3.0
            elif target_focus == 'balanced':
                ranking_score += 1.0  # Always somewhat valuable
            
            strategy_name = suggestion.get('strategy_name', '')
            if strategy_name in self.strategy_performance:
                historical_performance = self.strategy_performance[strategy_name]
                ranking_score += historical_performance * 2.0
            
            suggestion['ranking_score'] = ranking_score
        
        return sorted(suggestions, key=lambda x: x['ranking_score'], reverse=True)
    
    def _get_strategy_focus(self, strategy_name: str) -> str:
        """Get the primary focus area of a strategy."""
        focus_map = {
            'speed_focused': 'performance',
            'quality_focused': 'quality',
            'balanced': 'balanced',
            'resource_efficient': 'efficiency'
        }
        return focus_map.get(strategy_name, 'unknown')
    
    def record_strategy_performance(self, strategy_name: str, performance_score: float):
        """
        Record historical performance of a strategy.
        
        """
        if strategy_name not in self.strategy_performance:
            self.strategy_performance[strategy_name] = []
        
        self.strategy_performance[strategy_name].append(performance_score)
        
        if len(self.strategy_performance[strategy_name]) > 10:
            self.strategy_performance[strategy_name] = self.strategy_performance[strategy_name][-10:]