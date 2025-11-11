import re
import json
from collections import Counter
from design_constraints import DesignConstraintGenerator

class RecommendationEngine:
    def __init__(self):
        self.constraint_generator = DesignConstraintGenerator()
        
        # Chart type patterns with weights
        self.chart_patterns = {
            'Bar Chart': {
                'keywords': ['compare', 'comparison', 'comparative', 'compare across', 'versus', 'vs', 'different', 'between', 'among'],
                'contexts': ['regions', 'categories', 'groups', 'items', 'products', 'sales', 'revenue'],
                'weight': 1.0
            },
            'Line Chart': {
                'keywords': ['trend', 'over time', 'growth', 'change', 'evolution', 'progress', 'years', 'months', 'days', 'temporal'],
                'contexts': ['time', 'period', 'year', 'month', 'day', 'quarter', 'historical'],
                'weight': 1.0
            },
            'Pie Chart': {
                'keywords': ['proportion', 'percentage', 'share', 'distribution', 'breakdown', 'composition', 'part of whole'],
                'contexts': ['total', 'whole', 'parts', 'segments', 'categories'],
                'weight': 0.9
            },
            'Scatter Plot': {
                'keywords': ['relationship', 'correlation', 'association', 'between two', 'x and y', 'relationship between'],
                'contexts': ['variables', 'factors', 'relationship', 'correlation'],
                'weight': 0.85
            },
            'Area Chart': {
                'keywords': ['cumulative', 'stacked', 'total over time', 'accumulated'],
                'contexts': ['time', 'cumulative', 'stacked'],
                'weight': 0.8
            },
            'Heatmap': {
                'keywords': ['intensity', 'density', 'concentration', 'pattern', 'matrix'],
                'contexts': ['intensity', 'density', 'matrix', 'grid'],
                'weight': 0.75
            },
            'Histogram': {
                'keywords': ['distribution', 'frequency', 'how many', 'count', 'occurrence'],
                'contexts': ['distribution', 'frequency', 'count'],
                'weight': 0.8
            },
            'Box Plot': {
                'keywords': ['quartile', 'median', 'outliers', 'spread', 'variability', 'statistical'],
                'contexts': ['statistics', 'quartiles', 'outliers', 'spread'],
                'weight': 0.7
            }
        }
    
    def analyze(self, goal):
        """
        Analyze the goal and return chart type recommendation and design constraints.
        """
        goal_lower = goal.lower()
        
        # Calculate scores for each chart type
        chart_scores = {}
        
        for chart_type, pattern in self.chart_patterns.items():
            score = 0.0
            
            # Check keywords
            for keyword in pattern['keywords']:
                if keyword in goal_lower:
                    score += pattern['weight'] * 2.0
            
            # Check contexts
            for context in pattern['contexts']:
                if context in goal_lower:
                    score += pattern['weight'] * 1.5
            
            # Special pattern matching
            if self._matches_special_pattern(goal_lower, chart_type):
                score += pattern['weight'] * 3.0
            
            chart_scores[chart_type] = score
        
        # Get the best chart type
        best_chart = max(chart_scores.items(), key=lambda x: x[1])
        recommended_chart = best_chart[0] if best_chart[1] > 0 else 'Bar Chart'
        
        # Generate design constraints
        constraints = self.constraint_generator.generate(recommended_chart, goal)
        
        return {
            'chartType': recommended_chart,
            'constraints': constraints,
            'confidence': min(best_chart[1] / 10.0, 1.0)  # Normalize to 0-1
        }
    
    def _matches_special_pattern(self, goal_lower, chart_type):
        """Check for special patterns that strongly indicate a chart type."""
        patterns = {
            'Bar Chart': [
                r'compar(?:ative|ison|e)\s+(?:sales|revenue|performance|data)\s+(?:across|between|among)',
                r'show\s+(?:comparative|different)\s+',
                r'compare\s+\w+\s+(?:across|between|among)'
            ],
            'Line Chart': [
                r'(?:trend|growth|change)\s+(?:over|during|in)\s+\d+\s+(?:years?|months?|days?)',
                r'(?:show|display|highlight)\s+(?:trend|growth)',
                r'over\s+(?:time|the\s+years?|the\s+period)'
            ],
            'Pie Chart': [
                r'(?:proportion|percentage|share|breakdown)\s+(?:of|in)',
                r'part\s+of\s+whole',
                r'distribution\s+(?:of|across)'
            ],
            'Scatter Plot': [
                r'relationship\s+(?:between|of)',
                r'correlation\s+(?:between|of)',
                r'\w+\s+vs\s+\w+'
            ]
        }
        
        if chart_type in patterns:
            for pattern in patterns[chart_type]:
                if re.search(pattern, goal_lower):
                    return True
        
        return False

