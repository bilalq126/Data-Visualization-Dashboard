import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from io import BytesIO
import base64
from datetime import datetime

# Configure page
st.set_page_config(
    page_title="Data Visualization Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main {
        padding-top: 1rem;
    }
    .plot-container {
        background-color: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Title and description
    st.title("📊 Data Visualization Dashboard")
    st.markdown("Upload your CSV file and explore your data with interactive visualizations!")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a section", 
                               ["Upload & Overview", "Data Exploration", "Visualizations", "Advanced Analytics"])
    
    # File upload
    uploaded_file = st.sidebar.file_uploader(
        "Choose a CSV file",
        type="csv",
        help="Upload a CSV file to get started with data visualization"
    )
    
    if uploaded_file is not None:
        # Load data
        try:
            df = load_data(uploaded_file)
            st.session_state['data'] = df
            
            # Display different sections based on navigation
            if page == "Upload & Overview":
                show_data_overview(df)
            elif page == "Data Exploration":
                show_data_exploration(df)
            elif page == "Visualizations":
                show_visualizations(df)
            elif page == "Advanced Analytics":
                show_advanced_analytics(df)
                
        except Exception as e:
            st.error(f"Error loading file: {str(e)}")
            st.info("Please make sure your file is a valid CSV format.")
    else:
        show_welcome_page()

@st.cache_data
def load_data(uploaded_file):
    """Load and cache the uploaded CSV file"""
    df = pd.read_csv(uploaded_file)
    return df

def show_welcome_page():
    """Display welcome page when no file is uploaded"""
    st.markdown("""
    ## Welcome to the Data Visualization Dashboard! 🎉
    
    This dashboard helps you analyze and visualize your data with ease. Here's what you can do:
    
    ### 📈 Features Available:
    - **Data Upload**: Upload CSV files up to 200MB
    - **Data Overview**: Get insights about your dataset structure
    - **Interactive Filtering**: Filter data by columns and values
    - **Multiple Chart Types**: Histograms, scatter plots, pie charts, box plots, and more
    - **Statistical Analysis**: Correlation analysis, descriptive statistics
    - **Data Export**: Download filtered data and visualizations
    - **Advanced Analytics**: Missing data analysis, outlier detection
    
    ### 🚀 Getting Started:
    1. Upload a CSV file using the sidebar
    2. Explore your data in the "Upload & Overview" section
    3. Use filters in "Data Exploration" to focus on specific data
    4. Create beautiful visualizations in the "Visualizations" section
    5. Perform advanced analytics for deeper insights
    
    **Ready to start? Upload your CSV file in the sidebar!**
    """)

def show_data_overview(df):
    """Display data overview and basic information"""
    st.header("📋 Data Overview")
    
    # Basic info in columns
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Rows", len(df))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Columns", len(df.columns))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.1f} KB")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Missing Values", df.isnull().sum().sum())
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Display sample data
    st.subheader("📊 Sample Data")
    st.dataframe(df.head(10), use_container_width=True)
    
    # Column information
    st.subheader("📝 Column Information")
    col_info = pd.DataFrame({
        'Column Name': df.columns,
        'Data Type': df.dtypes,
        'Non-Null Count': df.count(),
        'Null Count': df.isnull().sum(),
        'Unique Values': df.nunique()
    })
    st.dataframe(col_info, use_container_width=True)
    
    # Quick statistics for numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        st.subheader("📈 Descriptive Statistics (Numeric Columns)")
        st.dataframe(df[numeric_cols].describe(), use_container_width=True)

def show_data_exploration(df):
    """Display data exploration with filtering options"""
    st.header("🔍 Data Exploration")
    
    # Filtering options in sidebar
    st.sidebar.subheader("🎛️ Filtering Options")
    
    # Column selection
    all_columns = df.columns.tolist()
    selected_columns = st.sidebar.multiselect(
        "Select Columns to Display",
        all_columns,
        default=all_columns[:5] if len(all_columns) >= 5 else all_columns
    )
    
    # Row filtering
    if st.sidebar.checkbox("Enable Row Filtering"):
        filter_column = st.sidebar.selectbox("Filter by Column", df.columns)
        
        if df[filter_column].dtype in ['object', 'category']:
            # Categorical filtering
            unique_values = df[filter_column].unique()
            selected_values = st.sidebar.multiselect(
                f"Select {filter_column} values",
                unique_values,
                default=unique_values
            )
            filtered_df = df[df[filter_column].isin(selected_values)]
        else:
            # Numeric filtering
            min_val, max_val = float(df[filter_column].min()), float(df[filter_column].max())
            selected_range = st.sidebar.slider(
                f"Select {filter_column} range",
                min_val, max_val, (min_val, max_val)
            )
            filtered_df = df[(df[filter_column] >= selected_range[0]) & 
                           (df[filter_column] <= selected_range[1])]
    else:
        filtered_df = df
    
    # Display filtered data
    if selected_columns:
        display_df = filtered_df[selected_columns]
    else:
        display_df = filtered_df
    
    st.subheader(f"📊 Filtered Data ({len(display_df)} rows)")
    st.dataframe(display_df, use_container_width=True)
    
    # Download filtered data
    if st.button("💾 Download Filtered Data"):
        csv = display_df.to_csv(index=False)
        b64 = base64.b64encode(csv.encode()).decode()
        href = f'<a href="data:file/csv;base64,{b64}" download="filtered_data.csv">Download CSV File</a>'
        st.markdown(href, unsafe_allow_html=True)
    
    # Data summary for filtered data
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Filtered Data Summary")
        st.write(f"Total rows: {len(display_df)}")
        st.write(f"Total columns: {len(display_df.columns)}")
        
        # Missing values per column
        missing_data = display_df.isnull().sum()
        if missing_data.sum() > 0:
            st.write("Missing values per column:")
            st.bar_chart(missing_data[missing_data > 0])
    
    with col2:
        # Data types distribution
        st.subheader("📊 Data Types")
        dtype_counts = display_df.dtypes.value_counts()
        fig_pie = px.pie(values=dtype_counts.values, names=dtype_counts.index, 
                        title="Distribution of Data Types")
        st.plotly_chart(fig_pie, use_container_width=True)

def show_visualizations(df):
    """Display various visualization options"""
    st.header("📊 Interactive Visualizations")
    
    # Visualization type selection
    viz_type = st.selectbox(
        "Choose Visualization Type",
        ["Histogram", "Scatter Plot", "Pie Chart", "Box Plot", "Line Chart", "Correlation Heatmap", "Bar Chart"]
    )
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    if viz_type == "Histogram":
        create_histogram(df, numeric_cols)
    elif viz_type == "Scatter Plot":
        create_scatter_plot(df, numeric_cols, categorical_cols)
    elif viz_type == "Pie Chart":
        create_pie_chart(df, categorical_cols)
    elif viz_type == "Box Plot":
        create_box_plot(df, numeric_cols, categorical_cols)
    elif viz_type == "Line Chart":
        create_line_chart(df, numeric_cols)
    elif viz_type == "Correlation Heatmap":
        create_correlation_heatmap(df, numeric_cols)
    elif viz_type == "Bar Chart":
        create_bar_chart(df, categorical_cols, numeric_cols)

def create_histogram(df, numeric_cols):
    """Create histogram visualization"""
    if not numeric_cols:
        st.warning("No numeric columns found for histogram.")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        selected_col = st.selectbox("Select Column", numeric_cols)
        bins = st.slider("Number of Bins", 10, 100, 30)
        color = st.color_picker("Choose Color", "#1f77b4")
    
    with col1:
        fig = px.histogram(df, x=selected_col, nbins=bins, 
                          title=f"Distribution of {selected_col}",
                          color_discrete_sequence=[color])
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    # Display statistics
    st.subheader("📊 Statistics")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Mean", f"{df[selected_col].mean():.2f}")
    with col2:
        st.metric("Median", f"{df[selected_col].median():.2f}")
    with col3:
        st.metric("Std Dev", f"{df[selected_col].std():.2f}")
    with col4:
        st.metric("Range", f"{df[selected_col].max() - df[selected_col].min():.2f}")

def create_scatter_plot(df, numeric_cols, categorical_cols):
    """Create scatter plot visualization"""
    if len(numeric_cols) < 2:
        st.warning("Need at least 2 numeric columns for scatter plot.")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        x_col = st.selectbox("X-axis", numeric_cols)
        y_col = st.selectbox("Y-axis", numeric_cols, index=1 if len(numeric_cols) > 1 else 0)
        
        color_col = None
        if categorical_cols:
            if st.checkbox("Color by Category"):
                color_col = st.selectbox("Color Column", categorical_cols)
        
        size_col = None
        if st.checkbox("Size by Value"):
            size_col = st.selectbox("Size Column", numeric_cols)
    
    with col1:
        fig = px.scatter(df, x=x_col, y=y_col, color=color_col, size=size_col,
                        title=f"{y_col} vs {x_col}", hover_data=df.columns[:5])
        st.plotly_chart(fig, use_container_width=True)
    
    # Correlation coefficient
    correlation = df[x_col].corr(df[y_col])
    st.metric("Correlation Coefficient", f"{correlation:.3f}")

def create_pie_chart(df, categorical_cols):
    """Create pie chart visualization"""
    if not categorical_cols:
        st.warning("No categorical columns found for pie chart.")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        selected_col = st.selectbox("Select Column", categorical_cols)
        max_categories = st.slider("Max Categories to Show", 5, 20, 10)
    
    with col1:
        # Get top categories
        value_counts = df[selected_col].value_counts().head(max_categories)
        
        fig = px.pie(values=value_counts.values, names=value_counts.index,
                    title=f"Distribution of {selected_col}")
        st.plotly_chart(fig, use_container_width=True)
    
    # Display value counts
    st.subheader("📊 Value Counts")
    st.dataframe(pd.DataFrame({'Category': value_counts.index, 'Count': value_counts.values}))

def create_box_plot(df, numeric_cols, categorical_cols):
    """Create box plot visualization"""
    if not numeric_cols:
        st.warning("No numeric columns found for box plot.")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        y_col = st.selectbox("Numeric Column", numeric_cols)
        x_col = None
        if categorical_cols:
            if st.checkbox("Group by Category"):
                x_col = st.selectbox("Category Column", categorical_cols)
    
    with col1:
        fig = px.box(df, y=y_col, x=x_col, title=f"Box Plot of {y_col}")
        st.plotly_chart(fig, use_container_width=True)

def create_line_chart(df, numeric_cols):
    """Create line chart visualization"""
    if not numeric_cols:
        st.warning("No numeric columns found for line chart.")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        y_cols = st.multiselect("Select Y columns", numeric_cols, default=numeric_cols[:1])
        
        # Check if there's a date column
        date_cols = []
        for col in df.columns:
            if 'date' in col.lower() or 'time' in col.lower():
                date_cols.append(col)
        
        x_col = None
        if date_cols:
            if st.checkbox("Use Date Column"):
                x_col = st.selectbox("Date Column", date_cols)
        
        if not x_col:
            x_col = st.selectbox("X-axis", df.columns, index=0)
    
    with col1:
        fig = go.Figure()
        for y_col in y_cols:
            fig.add_trace(go.Scatter(x=df[x_col], y=df[y_col], name=y_col, mode='lines+markers'))
        
        fig.update_layout(title=f"Line Chart: {', '.join(y_cols)} vs {x_col}",
                         xaxis_title=x_col, yaxis_title="Values")
        st.plotly_chart(fig, use_container_width=True)

def create_correlation_heatmap(df, numeric_cols):
    """Create correlation heatmap"""
    if len(numeric_cols) < 2:
        st.warning("Need at least 2 numeric columns for correlation heatmap.")
        return
    
    correlation_matrix = df[numeric_cols].corr()
    
    fig = px.imshow(correlation_matrix, 
                   title="Correlation Heatmap",
                   color_continuous_scale="RdBu_r",
                   aspect="auto")
    fig.update_layout(width=800, height=600)
    st.plotly_chart(fig, use_container_width=True)
    
    # Show highest correlations
    st.subheader("🔍 Highest Correlations")
    corr_pairs = []
    for i in range(len(correlation_matrix.columns)):
        for j in range(i+1, len(correlation_matrix.columns)):
            corr_pairs.append({
                'Column 1': correlation_matrix.columns[i],
                'Column 2': correlation_matrix.columns[j],
                'Correlation': correlation_matrix.iloc[i, j]
            })
    
    corr_df = pd.DataFrame(corr_pairs)
    corr_df = corr_df.reindex(corr_df['Correlation'].abs().sort_values(ascending=False).index)
    st.dataframe(corr_df.head(10))

def create_bar_chart(df, categorical_cols, numeric_cols):
    """Create bar chart visualization"""
    if not categorical_cols:
        st.warning("No categorical columns found for bar chart.")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        cat_col = st.selectbox("Category Column", categorical_cols)
        
        if numeric_cols:
            if st.checkbox("Use Numeric Values"):
                num_col = st.selectbox("Numeric Column", numeric_cols)
                agg_func = st.selectbox("Aggregation", ["sum", "mean", "count", "max", "min"])
            else:
                num_col = None
                agg_func = "count"
        else:
            num_col = None
            agg_func = "count"
    
    with col1:
        if num_col:
            if agg_func == "count":
                chart_data = df.groupby(cat_col)[num_col].count().reset_index()
            else:
                chart_data = df.groupby(cat_col)[num_col].agg(agg_func).reset_index()
            
            fig = px.bar(chart_data, x=cat_col, y=num_col,
                        title=f"{agg_func.title()} of {num_col} by {cat_col}")
        else:
            chart_data = df[cat_col].value_counts().reset_index()
            chart_data.columns = [cat_col, 'count']
            fig = px.bar(chart_data, x=cat_col, y='count',
                        title=f"Count by {cat_col}")
        
        st.plotly_chart(fig, use_container_width=True)

def show_advanced_analytics(df):
    """Display advanced analytics features"""
    st.header("🧪 Advanced Analytics")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Missing Data Analysis", "Outlier Detection", "Data Quality", "Export Options"])
    
    with tab1:
        st.subheader("🔍 Missing Data Analysis")
        
        # Missing data overview
        missing_data = df.isnull().sum()
        missing_percent = (missing_data / len(df)) * 100
        
        missing_df = pd.DataFrame({
            'Column': missing_data.index,
            'Missing Count': missing_data.values,
            'Missing Percentage': missing_percent.values
        })
        missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
        
        if len(missing_df) > 0:
            st.dataframe(missing_df)
            
            # Visualize missing data
            fig = px.bar(missing_df, x='Column', y='Missing Percentage',
                        title="Missing Data by Column")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.success("🎉 No missing data found in your dataset!")
    
    with tab2:
        st.subheader("📊 Outlier Detection")
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if numeric_cols:
            selected_col = st.selectbox("Select Column for Outlier Detection", numeric_cols)
            
            # Calculate outliers using IQR method
            Q1 = df[selected_col].quantile(0.25)
            Q3 = df[selected_col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = df[(df[selected_col] < lower_bound) | (df[selected_col] > upper_bound)]
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total Outliers", len(outliers))
            with col2:
                st.metric("Outlier Percentage", f"{(len(outliers)/len(df)*100):.1f}%")
            
            # Visualize outliers
            fig = px.box(df, y=selected_col, title=f"Outlier Detection for {selected_col}")
            st.plotly_chart(fig, use_container_width=True)
            
            if len(outliers) > 0:
                st.subheader("🔍 Outlier Records")
                st.dataframe(outliers)
        else:
            st.warning("No numeric columns found for outlier detection.")
    
    with tab3:
        st.subheader("✅ Data Quality Report")
        
        # Data quality metrics
        total_cells = df.shape[0] * df.shape[1]
        missing_cells = df.isnull().sum().sum()
        duplicate_rows = df.duplicated().sum()
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Data Completeness", f"{((total_cells-missing_cells)/total_cells*100):.1f}%")
        with col2:
            st.metric("Duplicate Rows", duplicate_rows)
        with col3:
            st.metric("Unique Rows", len(df) - duplicate_rows)
        
        # Data types consistency
        st.subheader("📋 Data Types Overview")
        dtype_info = pd.DataFrame({
            'Column': df.columns,
            'Data Type': df.dtypes,
            'Unique Values': df.nunique(),
            'Most Frequent Value': [df[col].mode().iloc[0] if len(df[col].mode()) > 0 else 'N/A' for col in df.columns]
        })
        st.dataframe(dtype_info)
    
    with tab4:
        st.subheader("💾 Export Options")
        
        # Export filtered data
        st.write("**Export Current Dataset:**")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📄 Export as CSV"):
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"data_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
        
        with col2:
            if st.button("📊 Export as Excel"):
                buffer = BytesIO()
                with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
                    df.to_excel(writer, sheet_name='Data', index=False)
                    
                    # Add summary sheet
                    summary = pd.DataFrame({
                        'Metric': ['Total Rows', 'Total Columns', 'Missing Values', 'Duplicate Rows'],
                        'Value': [len(df), len(df.columns), df.isnull().sum().sum(), df.duplicated().sum()]
                    })
                    summary.to_excel(writer, sheet_name='Summary', index=False)
                
                st.download_button(
                    label="Download Excel",
                    data=buffer.getvalue(),
                    file_name=f"data_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        
        with col3:
            if st.button("📈 Export Summary Report"):
                # Create a comprehensive report
                report = f"""
# Data Analysis Report
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Dataset Overview
- Total Rows: {len(df)}
- Total Columns: {len(df.columns)}
- Memory Usage: {df.memory_usage(deep=True).sum() / 1024:.1f} KB
- Missing Values: {df.isnull().sum().sum()}
- Duplicate Rows: {df.duplicated().sum()}

## Column Information
{df.dtypes.to_string()}

## Numeric Columns Summary
{df.describe().to_string() if len(df.select_dtypes(include=[np.number]).columns) > 0 else 'No numeric columns found'}

## Missing Data Summary
{df.isnull().sum().to_string()}
                """
                
                st.download_button(
                    label="Download Report",
                    data=report,
                    file_name=f"analysis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )

if __name__ == "__main__":
    main()
