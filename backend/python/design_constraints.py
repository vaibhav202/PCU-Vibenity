import random

class DesignConstraintGenerator:
    def __init__(self):
        # Color palettes for different chart types and contexts
        self.color_palettes = {
            'Bar Chart': {
                'comparative': {
                    'colors': ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899'],
                    'description': 'Use distinct, high-contrast colors for clear category differentiation'
                },
                'default': {
                    'colors': ['#3B82F6', '#60A5FA', '#93C5FD', '#DBEAFE'],
                    'description': 'Use a cohesive blue gradient for professional appearance'
                }
            },
            'Line Chart': {
                'trend': {
                    'colors': ['#3B82F6', '#10B981', '#F59E0B', '#EF4444'],
                    'description': 'Use vibrant, distinct colors for multiple trend lines'
                },
                'default': {
                    'colors': ['#3B82F6'],
                    'description': 'Use a single, prominent color for the main trend line'
                }
            },
            'Pie Chart': {
                'default': {
                    'colors': ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899', '#14B8A6', '#F97316'],
                    'description': 'Use diverse, vibrant colors with sufficient contrast between adjacent segments'
                }
            },
            'Scatter Plot': {
                'default': {
                    'colors': ['#3B82F6', '#10B981'],
                    'description': 'Use two complementary colors to distinguish data groups or variables'
                }
            },
            'Area Chart': {
                'default': {
                    'colors': ['#3B82F6', '#10B981', '#F59E0B', '#EF4444'],
                    'description': 'Use semi-transparent, layered colors for stacked areas'
                }
            },
            'Heatmap': {
                'default': {
                    'colors': ['#F0F9FF', '#BAE6FD', '#38BDF8', '#0EA5E9', '#0284C7'],
                    'description': 'Use a sequential color scale from light to dark for intensity representation'
                }
            },
            'Histogram': {
                'default': {
                    'colors': ['#3B82F6'],
                    'description': 'Use a single, consistent color for frequency bars'
                }
            },
            'Box Plot': {
                'default': {
                    'colors': ['#3B82F6', '#10B981', '#F59E0B'],
                    'description': 'Use distinct colors for different groups or categories'
                }
            }
        }
        
        # Axis scale recommendations
        self.axis_scales = {
            'Bar Chart': 'Use a linear scale starting from zero. Ensure consistent spacing between categories. Consider sorting bars by value for better readability.',
            'Line Chart': 'Use a linear time scale on X-axis. Y-axis should start from zero or near the minimum value. Include appropriate time intervals.',
            'Pie Chart': 'No axis scale needed. Ensure all segments are clearly labeled with percentages or values.',
            'Scatter Plot': 'Use linear scales on both axes. Ensure both axes start from appropriate baselines. Include grid lines for easier reading.',
            'Area Chart': 'Use linear time scale on X-axis. Y-axis should start from zero. Stack areas appropriately for cumulative visualization.',
            'Heatmap': 'Use categorical scales for both axes. Ensure clear labeling of rows and columns.',
            'Histogram': 'Use equal-width bins on X-axis. Y-axis represents frequency and should start from zero.',
            'Box Plot': 'Use categorical scale for groups. Y-axis should accommodate the full range of data values including outliers.'
        }
        
        # Labeling focus recommendations
        self.labeling_focus = {
            'Bar Chart': 'Focus on clear category labels on X-axis. Include value labels on top of bars for important comparisons. Use descriptive Y-axis label.',
            'Line Chart': 'Emphasize time period labels on X-axis. Include data point markers and values for key milestones. Clear Y-axis label for the metric.',
            'Pie Chart': 'Label each segment with category name and percentage. Consider using a legend if space is limited. Highlight the largest segment.',
            'Scatter Plot': 'Label both axes clearly with variable names and units. Include a legend if multiple groups are shown. Consider adding trend line labels.',
            'Area Chart': 'Label time periods on X-axis clearly. Include legend for different areas. Y-axis should clearly indicate the cumulative metric.',
            'Heatmap': 'Label all rows and columns clearly. Include a color scale legend. Consider adding value annotations in cells for precision.',
            'Histogram': 'Label X-axis with the variable being measured. Y-axis should be clearly marked as "Frequency" or "Count". Include bin range labels.',
            'Box Plot': 'Label groups clearly on X-axis. Include Y-axis label for the measured variable. Consider annotating median and quartile values.'
        }
    
    def generate(self, chart_type, goal):
        """Generate design constraints for a given chart type and goal."""
        goal_lower = goal.lower()
        
        # Determine color palette based on chart type and goal context
        palette_key = 'default'
        if chart_type == 'Bar Chart' and any(word in goal_lower for word in ['compare', 'comparative', 'comparison']):
            palette_key = 'comparative'
        elif chart_type == 'Line Chart' and any(word in goal_lower for word in ['trend', 'growth', 'multiple']):
            palette_key = 'trend'
        
        color_info = self.color_palettes.get(chart_type, {}).get(palette_key, {
            'colors': ['#3B82F6'],
            'description': 'Use professional, accessible colors'
        })
        
        return {
            'colorPalette': color_info['description'],
            'colorPaletteColors': color_info['colors'],
            'axisScale': self.axis_scales.get(chart_type, 'Use appropriate scales for your data type.'),
            'labelingFocus': self.labeling_focus.get(chart_type, 'Ensure all elements are clearly labeled.')
        }

