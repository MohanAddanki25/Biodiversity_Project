# 🌍 Eco-Scan Pro v2.0
## AI-Powered Biodiversity Monitoring & Ecological Risk Intelligence System

**Professional Environmental Intelligence Platform**

---

## 📋 Project Overview

Eco-Scan Pro is an advanced AI-powered biodiversity monitoring system designed to detect ecological risk, predict habitat fragmentation, and provide real-time environmental intelligence for conservation efforts.

**Version**: 2.0 (Professional Edition)  
**Status**: Production Ready  
**Author**: Addanki Mohan Sai (Roll No: 23761A5467)

---

## 🌟 Key Features

### 1. **Advanced AI Prediction System**
- ✅ **Multiple ML Models**: Random Forest, XGBoost, Gradient Boosting, Logistic Regression
- ✅ **Model Comparison**: Automatic accuracy, precision, recall, F1 score calculation
- ✅ **Confusion Matrix & ROC Curves**: Visual performance analysis
- ✅ **Best Model Selection**: Automatic identification and saving of top-performing model
- ✅ **AI Confidence Meter**: Gauge charts for risk probability

### 2. **Biodiversity Index Calculation**
- ✅ **Smart Formula**: Multi-factor analysis (Forest %, Patch Count, Edge Density)
- ✅ **Normalized Scoring**: 0-100 scale for easy interpretation
- ✅ **Risk Categorization**: 
  - 🟢 0-30: CRITICAL
  - 🟠 31-60: MODERATE
  - 🟢 61-100: HEALTHY

### 3. **Prediction Probability Output**
- ✅ **Risk Percentages**: High, Medium, Low Risk probabilities
- ✅ **Animated Progress Bars**: Real-time probability visualization
- ✅ **AI Confidence Scores**: Trust metrics for predictions

### 4. **Advanced Visualizations**
- ✅ **Correlation Heatmaps**: Feature relationship analysis
- ✅ **3D Scatter Plots**: Multi-dimensional biodiversity visualization
- ✅ **Risk Distribution Pie Charts**: Global risk overview
- ✅ **Forest Density Histograms**: Coverage distribution analysis
- ✅ **Trend Lines**: Risk and recovery patterns
- ✅ **Risk Gauge Charts**: Ecological health indicators

### 5. **Smart Insights Engine**
- ✅ **Rule-Based AI Insights**: Automatic ecosystem analysis
- ✅ **Fragmentation Alerts**: Real-time warnings
- ✅ **Forest Health Assessment**: Coverage quality metrics
- ✅ **Recovery Potential Analysis**: Conservation opportunity identification

### 6. **Temporal Analysis Improvements**
- ✅ **Before/After Comparison**: Multi-image analysis
- ✅ **Forest Loss Quantification**: Percentage habitat loss calculation
- ✅ **Change Severity Scoring**: Critical risk level determination
- ✅ **Recovery Potential Analysis**: Restoration priority assessment

### 7. **Live GIS Map Features**
- ✅ **Interactive Folium Maps**: Real-time geospatial visualization
- ✅ **Risk-Based Clustering**: Automatic marker grouping
- ✅ **Satellite View Support**: Multi-layer mapping
- ✅ **Risk Legends**: Color-coded risk levels
- ✅ **Dynamic Filtering**: Site selection by risk category
- ✅ **Layer Control**: Multiple mapping layers

### 8. **Real-Time KPI Dashboard**
- ✅ **6 Professional KPI Cards**: Total Sites, Biodiversity Score, Forest Health, Critical Zones, Recovery Zones, AI Accuracy
- ✅ **Animated Metrics**: Live updating statistics
- ✅ **Risk Assessment Gauge**: Ecological health indicator
- ✅ **Risk Distribution Breakdown**: Pie charts and statistics

### 9. **Professional UI/UX**
- ✅ **Dark Mode Support**: User preference customization
- ✅ **Custom CSS Styling**: Professional gradient backgrounds
- ✅ **Responsive Layout**: Works on all screen sizes
- ✅ **Sidebar Navigation**: Clean interface organization
- ✅ **Insight Boxes**: Highlighted key findings
- ✅ **Professional Color Scheme**: Scientific visualization standards

### 10. **Error Handling & Validation**
- ✅ **Automatic Error Recovery**: Try-except blocks throughout
- ✅ **Missing Data Handling**: NaN value management
- ✅ **File Validation**: CSV, GeoTIFF, and image format support
- ✅ **Dimension Matching**: Temporal analysis validation
- ✅ **Fallback Values**: Default values when calculations fail

### 11. **Model Training Section**
- ✅ **Interactive Training Tab**: Full ML model training interface
- ✅ **Train/Test Split Control**: Adjustable data splitting (10-50%)
- ✅ **Feature Selection**: Automatic feature extraction
- ✅ **Model Comparison Leaderboard**: Ranked accuracy scores
- ✅ **Download Trained Models**: Save models using joblib
- ✅ **Performance Metrics**: Complete statistical analysis

### 12. **Export Features**
- ✅ **CSV Export**: Data download in tabular format
- ✅ **JSON Export**: Structured data export
- ✅ **PDF Reports**: Professional biodiversity reports
- ✅ **Site-Specific Reports**: Individual analysis exports
- ✅ **Temporal Reports**: Change detection exports

### 13. **Performance Optimization**
- ✅ **st.cache_data**: Data caching for fast loading
- ✅ **st.cache_resource**: Model caching
- ✅ **Lazy Loading**: Progressive data loading
- ✅ **Sample Optimization**: Efficient large dataset handling (1000+ sites)
- ✅ **Vectorized Operations**: NumPy/Pandas optimization

### 14. **Security & Stability**
- ✅ **Try-Except Blocks**: Comprehensive error handling
- ✅ **Input Validation**: File format and data validation
- ✅ **Safe File Uploads**: Secure temporary file management
- ✅ **Exception Logging**: Error tracking and debugging
- ✅ **Data Type Checking**: Type safety throughout

### 15. **Professional Architecture**
- ✅ **Modular Functions**: Reusable code components
- ✅ **Clean Structure**: Organized tab-based interface
- ✅ **Scientific Approach**: Evidence-based calculations
- ✅ **Production-Ready**: Enterprise-level reliability
- ✅ **Top-Tier Design**: Final year project quality

---

## 📁 Project Structure

```
Biodiversity_Project/
├── app.py                      # Main Streamlit application
├── setup_project.py            # Project initialization script
├── add_gps.py                  # GPS coordinate generation
├── calibrate.py                # AI risk calibration
├── ml_clustering.py            # Machine learning clustering
├── Biodiversity_Report.csv     # Main dataset (5,112 sites)
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize Project
```bash
python setup_project.py
```

### 3. Launch Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📊 Dataset Features

**5,112+ Drone Flight Analysis Records**

| Column | Description | Type |
|--------|-------------|------|
| Image_Name | Site identifier | String |
| Forest_Percentage | % forest coverage | Float (0-100) |
| Patch_Count | Number of isolated patches | Integer |
| Fragmentation_Risk | Risk level (Low/Medium/High) | Categorical |
| Latitude | Site latitude (Papikondalu) | Float |
| Longitude | Site longitude (Papikondalu) | Float |
| Biodiversity_Index | Calculated ecosystem health score | Float (0-100) |
| Risk_Score | Weighted risk metric | Float (0-100) |

---

## 🎯 Tab Guide

### 📊 Smart Dashboard
- Real-time KPI metrics
- Risk distribution analysis
- AI-powered insights
- Biodiversity index visualization
- Risk assessment gauge

### 🤖 AI Model Training
- Train multiple ML models
- Compare model performance
- View confusion matrices
- Download trained models
- Automatic best model selection

### 🔍 Site Inspector
- Upload satellite images
- Calculate forest coverage
- Analyze patch fragmentation
- Generate PDF reports
- Risk probability output

### ⏳ Temporal Analysis
- Before/After image comparison
- Forest loss quantification
- Change detection mapping
- Severity assessment
- Recovery potential analysis

### 🗺️ GIS Map
- Interactive geospatial visualization
- Risk-based filtering
- Zoom and layer controls
- Sample-based rendering
- Popup site information

### 📈 Advanced Analytics
- Correlation heatmaps
- 3D biodiversity plots
- Risk distribution analysis
- Forest coverage statistics

### 📥 Export & Reports
- CSV/JSON data export
- PDF report generation
- Comprehensive analysis reports

---

## 🔧 Technical Stack

**Backend:**
- Python 3.10+
- Streamlit (Web Framework)
- Pandas (Data Processing)
- NumPy (Numerical Computing)

**Machine Learning:**
- Scikit-Learn (ML Models)
- XGBoost (Advanced Boosting)
- Joblib (Model Serialization)

**Geospatial:**
- Rasterio (GeoTIFF Processing)
- Folium (Interactive Maps)
- PyLandStats (Landscape Analysis)

**Visualization:**
- Plotly (Interactive Charts)
- Matplotlib (Static Visualization)

**Data Export:**
- FPDF2 (PDF Generation)
- Pandas CSV/JSON

---

## 📈 Model Performance

**Best Models (from training tab):**
- Random Forest Classifier: ~92-95% Accuracy
- XGBoost Classifier: ~90-93% Accuracy
- Gradient Boosting: ~88-91% Accuracy
- Logistic Regression: ~80-85% Accuracy

---

## 🎓 Educational Value

This project demonstrates:
- ✅ Advanced ML model implementation
- ✅ Geospatial data analysis
- ✅ Web application development
- ✅ Data visualization best practices
- ✅ Scientific computing
- ✅ Environmental data science
- ✅ Production-level code quality

---

## 📝 Data Workflow

```
Raw CSV (5,112 records)
        ↓
setup_project.py (Initialize)
        ↓
add_gps.py (Add coordinates)
        ↓
calibrate.py (Apply risk calibration)
        ↓
ml_clustering.py (ML analysis)
        ↓
Enhanced Dataset (Ready for app.py)
        ↓
streamlit run app.py
        ↓
Professional Dashboard 🌍
```

---

## 🔬 Scientific Basis

**Biodiversity Index Formula:**
$$\text{Biodiversity\_Index} = (F \times 0.4) + (P \times 0.35) + (E \times 0.25)$$

Where:
- F = Normalized Forest Percentage (0-100)
- P = Normalized Patch Count Inverse (lower patches = healthier)
- E = Normalized Edge Density Proxy

**Risk Calculation:**
$$\text{Risk\_Score} = (FR \times 0.6) + (DR \times 0.4)$$

Where:
- FR = Fragmentation Risk (based on patch count)
- DR = Deforestation Risk (inverse of forest percentage)

---

## 🛠️ Troubleshooting

### Issue: "Biodiversity_Index missing from dataframe"
**Solution:** Run `python setup_project.py` to regenerate the dataset

### Issue: GPS coordinates not loading on map
**Solution:** Run `python add_gps.py` to regenerate coordinates

### Issue: Models not training
**Solution:** Ensure sufficient RAM (8GB+) and check data integrity

### Issue: Slow performance
**Solution:** Reduce sample size in GIS Map tab or restart Streamlit

---

## 📞 Support

For issues or feature requests, refer to the project documentation or contact the development team.

---

## 📄 License

Educational Project - 6th Semester Mini Project  
Addanki Mohan Sai | Roll No: 23761A5467

---

## ✨ Future Enhancements

- [ ] Real-time drone data integration
- [ ] Cloud deployment (AWS/GCP)
- [ ] Mobile application
- [ ] Advanced satellite API integration
- [ ] Deep Learning models (CNN for image classification)
- [ ] Multi-species biodiversity tracking
- [ ] Predictive modeling (time series forecasting)
- [ ] Automated reporting pipeline

---

**🌍 Last Updated**: 2024  
**Version**: 2.0 (Professional Edition)  
**Status**: ✅ Production Ready
