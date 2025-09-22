# 📊 Data Visualization Dashboard

A powerful, interactive web-based data visualization dashboard built with Streamlit. Upload your CSV files and explore your data through beautiful, interactive visualizations with advanced analytics capabilities.

![Dashboard Screenshot 1](DVD_1.PNG)
![Dashboard Screenshot 2](DVD_2.PNG)
![Dashboard Screenshot 3](DVD_3.PNG)

## 🚀 Features

### 📈 Core Functionality
- **Easy CSV Upload**: Drag-and-drop CSV file upload with support for files up to 200MB
- **Data Overview**: Comprehensive dataset insights including shape, data types, and basic statistics
- **Interactive Filtering**: Dynamic data filtering by columns and value ranges
- **Real-time Analytics**: Live data exploration with instant feedback

### 📊 Visualization Types
- **Histograms**: Distribution analysis with customizable bins and colors
- **Scatter Plots**: Correlation analysis with optional color coding and sizing
- **Pie Charts**: Category distribution with customizable display limits
- **Box Plots**: Statistical distribution analysis with outlier detection
- **Line Charts**: Time series and trend analysis
- **Correlation Heatmaps**: Relationship analysis between numeric variables
- **Bar Charts**: Categorical data comparison with aggregation options

### 🔬 Advanced Analytics
- **Missing Data Analysis**: Comprehensive missing value detection and visualization
- **Outlier Detection**: IQR-based outlier identification with visual highlights
- **Data Quality Assessment**: Completeness metrics and duplicate detection
- **Statistical Analysis**: Descriptive statistics and correlation analysis

### 💾 Export Capabilities
- **CSV Export**: Download filtered datasets
- **Excel Export**: Multi-sheet workbooks with data and summary
- **Analysis Reports**: Comprehensive text-based data reports
- **Visualization Downloads**: Save charts and plots

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Visualizations**: Plotly Express, Plotly Graph Objects, Seaborn, Matplotlib
- **Styling**: Custom CSS with responsive design
- **Analytics**: Statistical analysis with SciPy integration

## 📋 Requirements

```
streamlit
pandas
plotly
numpy
seaborn
matplotlib
xlsxwriter
```

## ⚡ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/Data-Visualization-Dashboard.git
   cd Data-Visualization-Dashboard
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install manually:
   ```bash
   pip install streamlit pandas plotly numpy seaborn matplotlib xlsxwriter
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to `http://localhost:8501`

## 📖 Usage Guide

### Getting Started
1. **Launch** the application using `streamlit run app.py`
2. **Upload** your CSV file using the sidebar file uploader
3. **Navigate** through different sections using the sidebar menu

### Sections Overview

#### 📋 Upload & Overview
- View basic dataset information (rows, columns, memory usage)
- Examine sample data and column details
- Get descriptive statistics for numeric columns

#### 🔍 Data Exploration
- **Column Selection**: Choose specific columns to display
- **Row Filtering**: Filter data by categorical values or numeric ranges
- **Data Export**: Download filtered datasets
- **Data Summary**: View filtered data statistics and type distributions

#### 📊 Visualizations
- **Histogram**: Analyze data distributions
  - Customizable bin counts
  - Color selection
  - Statistical overlays
- **Scatter Plot**: Explore relationships between variables
  - Color coding by categories
  - Size mapping by values
  - Correlation coefficients
- **Pie Chart**: Visualize category distributions
  - Configurable category limits
  - Interactive legends
- **Box Plot**: Statistical distribution analysis
  - Outlier detection
  - Group comparisons
- **Line Chart**: Time series and trend analysis
  - Multiple variable plotting
  - Date column support
- **Correlation Heatmap**: Variable relationship analysis
  - Color-coded correlation matrix
  - Top correlation identification
- **Bar Chart**: Category comparisons
  - Multiple aggregation functions
  - Customizable grouping

#### 🧪 Advanced Analytics
- **Missing Data Analysis**
  - Column-wise missing value counts
  - Percentage calculations
  - Visual missing data patterns
- **Outlier Detection**
  - IQR-based outlier identification
  - Interactive outlier visualization
  - Outlier record examination
- **Data Quality Assessment**
  - Completeness metrics
  - Duplicate detection
  - Data type consistency
- **Export Options**
  - Multiple format support (CSV, Excel, Text)
  - Automated report generation
  - Timestamp-based file naming

## 🎨 User Interface Features

- **Responsive Design**: Optimized for desktop and tablet viewing
- **Custom Styling**: Professional appearance with custom CSS
- **Interactive Elements**: Real-time updates and feedback
- **Navigation**: Intuitive sidebar navigation
- **Visual Feedback**: Loading indicators and success messages
- **Error Handling**: Graceful error messages and recovery options

## 📊 Supported Data Types

- **Numeric**: Integer, Float, Complex
- **Categorical**: String, Object, Category
- **Temporal**: Date, DateTime (with automatic detection)
- **Boolean**: True/False values

## 🔧 Configuration

The dashboard automatically detects:
- Data types for optimal visualization suggestions
- Date/time columns for time series analysis
- Categorical vs. numeric columns for appropriate chart types
- Missing data patterns for quality assessment

## 📝 Example Workflows

### Basic Data Exploration
1. Upload CSV file
2. Review data overview and statistics
3. Apply filters to focus on specific data subsets
4. Export filtered data for further analysis

### Visualization Creation
1. Navigate to Visualizations section
2. Select appropriate chart type for your data
3. Configure chart parameters (columns, colors, grouping)
4. Interpret results and insights

### Advanced Analysis
1. Check data quality in Advanced Analytics
2. Identify and analyze outliers
3. Examine missing data patterns
4. Generate comprehensive reports

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


## 🎯 Future Enhancements

- Machine learning model integration
- Real-time data streaming support
- Additional chart types (Sankey, Sunburst, etc.)
- Database connectivity options
- User authentication and session management
- Custom theme support
- API integration capabilities

---

**Made with ❤️ using Streamlit**

