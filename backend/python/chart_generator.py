import os
import json
import io
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, PieChart, ScatterChart, Reference
from openpyxl.drawing.image import Image
from openpyxl.styles import Font, Alignment, PatternFill
from docx import Document
from docx.shared import Inches, Pt
from pptx import Presentation
from pptx.util import Inches as PptInches
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RlImage, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
import base64

class ChartGenerator:
    def __init__(self):
        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 8)
        plt.rcParams['font.size'] = 10
        
    def generate_all_formats(self, goal, chart_type, constraints_json, data_file, output_dir):
        """Generate charts in all formats: PDF, XLSX, DOCX, PPTX"""
        constraints = json.loads(constraints_json) if constraints_json else {}
        
        # Load data if provided
        data = None
        if data_file:
            data = self._load_data(data_file)
        else:
            # Generate sample data based on goal and chart type
            data = self._generate_sample_data(chart_type, goal)
        
        # Generate chart image
        chart_image_path = self._generate_chart_image(
            data, chart_type, constraints, output_dir
        )
        
        # Generate all formats
        self._generate_pdf(chart_image_path, goal, chart_type, constraints, output_dir)
        self._generate_xlsx(data, chart_type, constraints, output_dir)
        self._generate_docx(chart_image_path, goal, chart_type, constraints, output_dir)
        self._generate_pptx(chart_image_path, goal, chart_type, constraints, output_dir)
    
    def _load_data(self, file):
        """Load data from uploaded file"""
        try:
            filename = file.filename.lower()
            if filename.endswith('.csv'):
                data = self._read_csv_with_encodings(file)
            elif filename.endswith(('.xlsx', '.xls')):
                file.stream.seek(0)
                data = pd.read_excel(file)
            elif filename.endswith('.json'):
                file.stream.seek(0)
                data = pd.read_json(file)
            else:
                return None
            
            # Clean the data
            data = self._clean_data(data)
            return data
        except Exception as e:
            print(f"Error loading data: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _read_csv_with_encodings(self, file):
        """Attempt to read CSV using multiple encodings"""
        encodings_to_try = ['utf-8', 'utf-8-sig', 'latin1', 'cp1252']
        last_error = None
        
        for encoding in encodings_to_try:
            try:
                file.stream.seek(0)
                return pd.read_csv(file, encoding=encoding)
            except UnicodeDecodeError as e:
                last_error = e
                continue
        
        # Fallback: read raw bytes and decode with errors replaced
        try:
            file.stream.seek(0)
            raw_bytes = file.stream.read()
            text = raw_bytes.decode('utf-8', errors='replace')
            file.stream.seek(0)
            return pd.read_csv(io.StringIO(text))
        except Exception as e:
            last_error = last_error or e
            print(f"Failed to read CSV with fallback decoding: {last_error}")
            raise last_error
    
    def _clean_data(self, data):
        """Clean and prepare data for visualization"""
        # Remove completely empty rows and columns
        data = data.dropna(how='all').dropna(axis=1, how='all')
        
        # Reset index
        data = data.reset_index(drop=True)
        
        # Convert object columns to string if they contain mixed types
        for col in data.columns:
            if data[col].dtype == 'object':
                # Try to convert to numeric first
                try:
                    data[col] = pd.to_numeric(data[col], errors='ignore')
                except:
                    pass
        
        return data
    
    def _select_columns(self, data, chart_type):
        """Intelligently select appropriate columns for the chart type"""
        if data is None or len(data.columns) == 0:
            return None, None
        
        numeric_cols = data.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = data.select_dtypes(exclude=[np.number]).columns.tolist()
        
        # If we have at least 2 columns, use them
        if len(data.columns) >= 2:
            if chart_type in ['Bar Chart', 'Pie Chart']:
                # For bar/pie: first categorical or first column for categories, first numeric for values
                x_col = categorical_cols[0] if categorical_cols else data.columns[0]
                y_col = numeric_cols[0] if numeric_cols else data.columns[1] if len(data.columns) > 1 else data.columns[0]
            elif chart_type in ['Line Chart', 'Area Chart']:
                # For line/area: first column for X (time/category), first numeric for Y
                x_col = data.columns[0]
                y_col = numeric_cols[0] if numeric_cols else data.columns[1] if len(data.columns) > 1 else data.columns[0]
            elif chart_type == 'Scatter Plot':
                # For scatter: two numeric columns
                if len(numeric_cols) >= 2:
                    x_col = numeric_cols[0]
                    y_col = numeric_cols[1]
                else:
                    x_col = data.columns[0]
                    y_col = data.columns[1] if len(data.columns) > 1 else data.columns[0]
            elif chart_type == 'Histogram':
                # For histogram: prefer a numeric column named like 'age' if present
                preferred = None
                for col in numeric_cols:
                    name = str(col).lower()
                    if any(key in name for key in ['age', 'score', 'amount', 'value']):
                        preferred = col
                        break
                y_col = preferred if preferred else (numeric_cols[0] if numeric_cols else data.columns[0])
                x_col = None
            else:
                # Default: first two columns
                x_col = data.columns[0]
                y_col = data.columns[1] if len(data.columns) > 1 else data.columns[0]
        else:
            # Only one column - use it for values
            x_col = None
            y_col = data.columns[0]
        
        return x_col, y_col
    
    def _generate_sample_data(self, chart_type, goal):
        """Generate sample data based on chart type and goal"""
        np.random.seed(42)
        
        if 'comparative' in goal.lower() or 'compare' in goal.lower():
            # Bar chart data
            categories = ['North', 'South', 'East', 'West', 'Central']
            values = np.random.randint(100, 1000, len(categories))
            return pd.DataFrame({'Category': categories, 'Value': values})
        
        elif 'trend' in goal.lower() or 'growth' in goal.lower() or 'over time' in goal.lower():
            # Line chart data
            years = list(range(2019, 2024))
            values = np.random.randint(500, 1500, len(years))
            return pd.DataFrame({'Year': years, 'Value': values})
        
        elif 'proportion' in goal.lower() or 'percentage' in goal.lower():
            # Pie chart data
            categories = ['Category A', 'Category B', 'Category C', 'Category D']
            values = np.random.randint(10, 50, len(categories))
            return pd.DataFrame({'Category': categories, 'Value': values})
        
        elif 'relationship' in goal.lower() or 'correlation' in goal.lower():
            # Scatter plot data
            x = np.random.randn(50) * 10 + 50
            y = x * 1.5 + np.random.randn(50) * 5
            return pd.DataFrame({'X': x, 'Y': y})
        
        else:
            # Default bar chart
            categories = ['A', 'B', 'C', 'D', 'E']
            values = np.random.randint(100, 500, len(categories))
            return pd.DataFrame({'Category': categories, 'Value': values})
    
    def _generate_chart_image(self, data, chart_type, constraints, output_dir):
        """Generate chart as image file"""
        if data is None or len(data) == 0:
            raise ValueError("No data available for chart generation")
        
        # Select appropriate columns
        x_col, y_col = self._select_columns(data, chart_type)
        
        if y_col is None:
            raise ValueError("Could not determine appropriate columns for chart")
        
        fig, ax = plt.subplots(figsize=(12, 8))
        colors_list = constraints.get('colorPaletteColors', ['#3B82F6'])
        
        # Prepare data
        if x_col:
            x_data = data[x_col].dropna()
            y_data = data[y_col].dropna()
            # Align data by index
            aligned_data = pd.DataFrame({x_col: x_data, y_col: y_data}).dropna()
            x_values = aligned_data[x_col]
            y_values = aligned_data[y_col]
        else:
            y_values = data[y_col].dropna()
            x_values = None
        
        if chart_type == 'Bar Chart':
            if x_col is None:
                x_values = range(len(y_values))
                x_labels = [str(i) for i in range(len(y_values))]
            else:
                x_labels = [str(v) for v in x_values]
            
            # Convert x to numeric indices for positioning
            x_pos = range(len(x_values))
            # Limit colors by default; only use multiple distinct colors if palette suggests it
            palette_hint = str(constraints.get('colorPalette', '')).lower()
            if 'distinct' in palette_hint or 'vibrant' in palette_hint:
                bar_colors = colors_list[:len(x_labels)]
            else:
                bar_colors = colors_list[0] if len(colors_list) > 0 else '#3B82F6'
            bars = ax.bar(x_pos, y_values, color=bar_colors)
            ax.set_xticks(x_pos)
            ax.set_xticklabels(x_labels, rotation=45, ha='right')
            ax.set_xlabel(x_col if x_col else 'Category', fontsize=12, fontweight='bold')
            ax.set_ylabel(y_col, fontsize=12, fontweight='bold')
            ax.set_title('Bar Chart Visualization', fontsize=14, fontweight='bold', pad=20)
            ax.grid(True, alpha=0.3, axis='y')
            # Add padding/margins
            self._apply_axis_padding(ax, np.arange(len(y_values)), y_values, chart_type)
            
        elif chart_type == 'Line Chart':
            if x_col is None:
                x_values = range(len(y_values))
            else:
                # Sort by x values if numeric
                if pd.api.types.is_numeric_dtype(x_values):
                    sort_idx = x_values.argsort()
                    x_values = x_values.iloc[sort_idx]
                    y_values = y_values.iloc[sort_idx]
            
            # Ensure numeric for line chart
            if not pd.api.types.is_numeric_dtype(x_values):
                x_values = range(len(x_values))
            
            ax.plot(x_values, y_values, marker='o', linewidth=2, 
                   markersize=8, color=colors_list[0])
            ax.set_xlabel(x_col if x_col else 'Index', fontsize=12, fontweight='bold')
            ax.set_ylabel(y_col, fontsize=12, fontweight='bold')
            ax.set_title('Line Chart - Trend Visualization', fontsize=14, fontweight='bold', pad=20)
            ax.grid(True, alpha=0.3)
            # Add padding/margins
            self._apply_axis_padding(ax, x_values, y_values, chart_type)
            
        elif chart_type == 'Pie Chart':
            if x_col is None:
                labels = [f'Item {i+1}' for i in range(len(y_values))]
            else:
                labels = [str(v) for v in x_values]
            
            # Limit colors to number of segments
            segment_colors = colors_list[:len(labels)] if len(colors_list) > 0 else None
            ax.pie(y_values, labels=labels, autopct='%1.1f%%',
                  colors=segment_colors, startangle=90)
            ax.set_title('Pie Chart - Distribution', fontsize=14, fontweight='bold', pad=20)
            
        elif chart_type == 'Scatter Plot':
            if x_col is None:
                x_values = range(len(y_values))
            
            # Ensure both are numeric
            if not pd.api.types.is_numeric_dtype(x_values):
                x_values = pd.to_numeric(x_values, errors='coerce')
            if not pd.api.types.is_numeric_dtype(y_values):
                y_values = pd.to_numeric(y_values, errors='coerce')
            
            # Remove any NaN values
            valid_mask = ~(pd.isna(x_values) | pd.isna(y_values))
            x_values = x_values[valid_mask]
            y_values = y_values[valid_mask]
            
            ax.scatter(x_values, y_values, color=colors_list[0], 
                      s=100, alpha=0.6)
            ax.set_xlabel(x_col if x_col else 'X', fontsize=12, fontweight='bold')
            ax.set_ylabel(y_col, fontsize=12, fontweight='bold')
            ax.set_title('Scatter Plot - Relationship Analysis', fontsize=14, fontweight='bold', pad=20)
            ax.grid(True, alpha=0.3)
            # Add padding/margins
            self._apply_axis_padding(ax, x_values, y_values, chart_type)
            
        elif chart_type == 'Area Chart':
            if x_col is None:
                x_values = range(len(y_values))
            else:
                # Sort by x values if numeric
                if pd.api.types.is_numeric_dtype(x_values):
                    sort_idx = x_values.argsort()
                    x_values = x_values.iloc[sort_idx]
                    y_values = y_values.iloc[sort_idx]
            
            # Ensure numeric
            if not pd.api.types.is_numeric_dtype(x_values):
                x_values = range(len(x_values))
            
            ax.fill_between(x_values, y_values, alpha=0.6, color=colors_list[0])
            ax.plot(x_values, y_values, color=colors_list[0], linewidth=2)
            ax.set_xlabel(x_col if x_col else 'Index', fontsize=12, fontweight='bold')
            ax.set_ylabel(y_col, fontsize=12, fontweight='bold')
            ax.set_title('Area Chart - Cumulative Visualization', fontsize=14, fontweight='bold', pad=20)
            ax.grid(True, alpha=0.3)
            # Add padding/margins
            self._apply_axis_padding(ax, x_values, y_values, chart_type)
            
        elif chart_type == 'Histogram':
            # Ensure numeric
            if not pd.api.types.is_numeric_dtype(y_values):
                y_values = pd.to_numeric(y_values, errors='coerce').dropna()
            
            bins = min(20, len(y_values.unique())) if len(y_values) > 0 else 10
            ax.hist(y_values, bins=bins, color=colors_list[0], edgecolor='black', alpha=0.7)
            ax.set_xlabel(y_col, fontsize=12, fontweight='bold')
            ax.set_ylabel('Frequency', fontsize=12, fontweight='bold')
            ax.set_title('Histogram - Distribution', fontsize=14, fontweight='bold', pad=20)
            ax.grid(True, alpha=0.3, axis='y')
            # Add padding/margins
            self._apply_axis_padding(ax, None, y_values, chart_type)
        
        plt.tight_layout()
        image_path = os.path.join(output_dir, 'chart.png')
        plt.savefig(image_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return image_path

    def _apply_axis_padding(self, ax, x_values, y_values, chart_type):
        """Apply dynamic padding and margin to avoid label/value overlap when data is dense."""
        try:
            # General margins
            ax.margins(x=0.05, y=0.10)

            # Dynamic ticks and rotation for dense x
            if x_values is not None:
                try:
                    n = len(x_values)
                    if n > 12:
                        ax.locator_params(axis='x', nbins=10)
                        plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
                        plt.subplots_adjust(bottom=0.2)
                except Exception:
                    pass

            # Y padding
            if y_values is not None and len(y_values) > 0:
                try:
                    y_arr = np.array(y_values, dtype=float)
                    y_min = np.nanmin(y_arr)
                    y_max = np.nanmax(y_arr)
                    if np.isfinite(y_min) and np.isfinite(y_max):
                        span = y_max - y_min
                        if span == 0:
                            span = max(abs(y_max), 1.0)
                        pad = span * 0.08
                        ax.set_ylim(y_min - pad, y_max + pad)
                except Exception:
                    pass

            # X padding for numeric x
            if x_values is not None:
                try:
                    x_arr = np.array(x_values, dtype=float)
                    if np.isfinite(x_arr).all():
                        x_min = np.nanmin(x_arr)
                        x_max = np.nanmax(x_arr)
                        span = x_max - x_min
                        if span == 0:
                            span = max(abs(x_max), 1.0)
                        pad = span * 0.05
                        ax.set_xlim(x_min - pad, x_max + pad)
                except Exception:
                    pass

            # For bar charts, ensure a bit of headroom on top
            if chart_type == 'Bar Chart' and y_values is not None and len(y_values) > 0:
                try:
                    top = np.nanmax(np.array(y_values, dtype=float))
                    ax.set_ylim(top=top * 1.12 if np.isfinite(top) else None)
                except Exception:
                    pass
        except Exception:
            # Non-fatal; keep defaults
            pass
    
    def _generate_pdf(self, chart_image_path, goal, chart_type, constraints, output_dir):
        """Generate PDF with chart"""
        pdf_path = os.path.join(output_dir, 'chart.pdf')
        doc = SimpleDocTemplate(pdf_path, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Title
        title = Paragraph(f"<b>Data Visualization Report</b>", styles['Title'])
        story.append(title)
        story.append(Spacer(1, 12))
        
        # Goal
        goal_text = Paragraph(f"<b>Goal:</b> {goal}", styles['Normal'])
        story.append(goal_text)
        story.append(Spacer(1, 12))
        
        # Chart Type
        chart_type_text = Paragraph(f"<b>Recommended Chart Type:</b> {chart_type}", styles['Normal'])
        story.append(chart_type_text)
        story.append(Spacer(1, 12))
        
        # Chart Image
        img = RlImage(chart_image_path, width=6*inch, height=4*inch)
        story.append(img)
        story.append(Spacer(1, 12))
        
        # Constraints
        constraints_title = Paragraph("<b>Design Constraints:</b>", styles['Heading2'])
        story.append(constraints_title)
        story.append(Spacer(1, 6))
        
        color_text = Paragraph(f"<b>Color Palette:</b> {constraints.get('colorPalette', 'N/A')}", styles['Normal'])
        story.append(color_text)
        story.append(Spacer(1, 6))
        
        axis_text = Paragraph(f"<b>Axis Scale:</b> {constraints.get('axisScale', 'N/A')}", styles['Normal'])
        story.append(axis_text)
        story.append(Spacer(1, 6))
        
        label_text = Paragraph(f"<b>Labeling Focus:</b> {constraints.get('labelingFocus', 'N/A')}", styles['Normal'])
        story.append(label_text)
        
        doc.build(story)
    
    def _generate_xlsx(self, data, chart_type, constraints, output_dir):
        """Generate XLSX with chart"""
        if data is None or len(data) == 0:
            return
        
        xlsx_path = os.path.join(output_dir, 'chart.xlsx')
        wb = Workbook()
        ws = wb.active
        ws.title = "Data & Chart"
        
        # Select columns for chart
        x_col, y_col = self._select_columns(data, chart_type)
        
        # Prepare chart data (only the columns we need)
        if x_col and y_col:
            chart_data = data[[x_col, y_col]].dropna()
        elif y_col:
            chart_data = pd.DataFrame({y_col: data[y_col].dropna()})
            if x_col is None:
                chart_data.insert(0, 'Index', range(len(chart_data)))
                x_col = 'Index'
        else:
            chart_data = data
        
        # Write all original data
        for col_idx, col_name in enumerate(data.columns, 1):
            cell = ws.cell(row=1, column=col_idx)
            cell.value = col_name
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
            cell.font = Font(bold=True, color="FFFFFF")
        
        for row_idx, row in enumerate(data.values, 2):
            for col_idx, value in enumerate(row, 1):
                ws.cell(row=row_idx, column=col_idx).value = value
        
        # Create chart using selected columns
        chart_row = len(data) + 3
        
        # Find column indices for chart data
        x_col_idx = data.columns.get_loc(x_col) + 1 if x_col and x_col in data.columns else 1
        y_col_idx = data.columns.get_loc(y_col) + 1 if y_col and y_col in data.columns else 2
        
        if chart_type == 'Bar Chart':
            chart = BarChart()
            chart.type = "col"
            chart.style = 10
            chart.title = "Bar Chart Visualization"
            chart.y_axis.title = y_col if y_col else 'Value'
            chart.x_axis.title = x_col if x_col else 'Category'
            
            data_ref = Reference(ws, min_col=y_col_idx, min_row=1, max_row=len(chart_data)+1)
            cats_ref = Reference(ws, min_col=x_col_idx, min_row=2, max_row=len(chart_data)+1)
            chart.add_data(data_ref, titles_from_data=True)
            chart.set_categories(cats_ref)
            ws.add_chart(chart, f"A{chart_row}")
            
        elif chart_type == 'Line Chart':
            chart = LineChart()
            chart.title = "Line Chart - Trend"
            chart.y_axis.title = y_col if y_col else 'Value'
            chart.x_axis.title = x_col if x_col else 'Index'
            
            data_ref = Reference(ws, min_col=y_col_idx, min_row=1, max_row=len(chart_data)+1)
            cats_ref = Reference(ws, min_col=x_col_idx, min_row=2, max_row=len(chart_data)+1)
            chart.add_data(data_ref, titles_from_data=True)
            chart.set_categories(cats_ref)
            ws.add_chart(chart, f"A{chart_row}")
            
        elif chart_type == 'Pie Chart':
            chart = PieChart()
            chart.title = "Pie Chart - Distribution"
            
            data_ref = Reference(ws, min_col=y_col_idx, min_row=1, max_row=len(chart_data)+1)
            cats_ref = Reference(ws, min_col=x_col_idx, min_row=2, max_row=len(chart_data)+1)
            chart.add_data(data_ref, titles_from_data=True)
            chart.set_categories(cats_ref)
            ws.add_chart(chart, f"A{chart_row}")
        
        wb.save(xlsx_path)
    
    def _generate_docx(self, chart_image_path, goal, chart_type, constraints, output_dir):
        """Generate DOCX with chart"""
        docx_path = os.path.join(output_dir, 'chart.docx')
        doc = Document()
        
        # Title
        title = doc.add_heading('Data Visualization Report', 0)
        
        # Goal
        doc.add_heading('Goal', level=1)
        doc.add_paragraph(goal)
        
        # Chart Type
        doc.add_heading('Recommended Chart Type', level=1)
        doc.add_paragraph(chart_type)
        
        # Chart Image
        doc.add_heading('Visualization', level=1)
        doc.add_picture(chart_image_path, width=Inches(6))
        
        # Constraints
        doc.add_heading('Design Constraints', level=1)
        
        doc.add_heading('Color Palette', level=2)
        doc.add_paragraph(constraints.get('colorPalette', 'N/A'))
        
        doc.add_heading('Axis Scale', level=2)
        doc.add_paragraph(constraints.get('axisScale', 'N/A'))
        
        doc.add_heading('Labeling Focus', level=2)
        doc.add_paragraph(constraints.get('labelingFocus', 'N/A'))
        
        doc.save(docx_path)
    
    def _generate_pptx(self, chart_image_path, goal, chart_type, constraints, output_dir):
        """Generate PPTX with chart"""
        pptx_path = os.path.join(output_dir, 'chart.pptx')
        prs = Presentation()
        prs.slide_width = PptInches(10)
        prs.slide_height = PptInches(7.5)
        
        # Title slide
        slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(slide_layout)
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        title.text = "Data Visualization Report"
        subtitle.text = f"Goal: {goal}"
        
        # Chart slide
        slide_layout = prs.slide_layouts[5]  # Blank layout
        slide = prs.slides.add_slide(slide_layout)
        
        # Add title
        left = PptInches(0.5)
        top = PptInches(0.5)
        width = PptInches(9)
        height = PptInches(0.8)
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.text = f"{chart_type} Visualization"
        tf.paragraphs[0].font.size = PptInches(0.3)
        tf.paragraphs[0].font.bold = True
        
        # Add chart image
        left = PptInches(1)
        top = PptInches(1.5)
        width = PptInches(8)
        slide.shapes.add_picture(chart_image_path, left, top, width=width)
        
        # Constraints slide
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Design Constraints"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = f"Color Palette: {constraints.get('colorPalette', 'N/A')}"
        
        p = tf.add_paragraph()
        p.text = f"Axis Scale: {constraints.get('axisScale', 'N/A')}"
        
        p = tf.add_paragraph()
        p.text = f"Labeling Focus: {constraints.get('labelingFocus', 'N/A')}"
        
        prs.save(pptx_path)

