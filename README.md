# 🔬 Material Analysis Dashboard

> AI-powered web application for analyzing chemical composition data of metallurgical materials using Django and Google Gemini

[![Python](https://img.shields.ttps://img.shields.io//img.shields.io

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Demo](#demo)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

***

## 🌟 Overview

Material Analysis Dashboard is a full-stack web application designed for materials scientists and metallurgists to analyze chemical composition data from Excel files. The platform combines traditional statistical analysis with AI-powered insights using Google's Gemini 2.5 Flash model.

### What Problem Does This Solve?

Material scientists often work with complex Excel datasets containing oxide compositions (SiO₂, Al₂O₃, FeO, etc.) from laboratory analysis. Traditional tools like Excel or MATLAB require manual calculations, lack AI integration, and don't provide real-time interactive analysis. This dashboard automates:

- Statistical range calculations
- Material classification (slag, ceramic, glass, etc.)
- Correlation analysis
- Data normalization
- Cross-sheet comparisons
- Natural language Q&A about the data

***

## ✨ Features

### 📊 **Data Analysis**
- **Oxide Ranges**: Calculate min, max, mean, and range for all oxide compounds
- **Multi-Sheet Support**: Switch between sheets dynamically
- **Data Manipulation**: Remove unwanted oxides and renormalize to 100%
- **CSV Export**: Download processed data

### 📈 **Visualizations**
- **XY Scatter Plots**: Cross-sheet correlation plots with trend lines and R² values
- **Correlation Analysis**: Pearson correlation matrices with bar charts
- **Interactive Charts**: Publication-quality plots using Matplotlib

### 🤖 **AI-Powered Insights**
- **Material Classification**: Rule-based + AI classification (e.g., "SLAG", "CERAMIC")
- **Natural Language Q&A**: Ask Gemini questions like:
  - "What processing temperature would you recommend?"
  - "What are potential applications for this material?"
  - "How can I reduce iron content?"
- **Context-Aware Responses**: AI has full access to your data statistics

### 🔐 **Technical Highlights**
- Session-based file handling (no database required)
- RESTful API architecture
- Responsive Bootstrap 5 UI
- Real-time analysis (<5 seconds for most operations)
- CSRF protection for security

***

## 🎥 Demo

> **Live Demo**: [Coming Soon]

### Quick Start Video
[Add a 2-minute demo video showing: upload → ranges → classification → AI chat]

***

## 🛠️ Tech Stack

### Backend
- **Framework**: Django 4.2.7
- **Language**: Python 3.12
- **Data Processing**: Pandas, NumPy, SciPy
- **Visualization**: Matplotlib, Seaborn
- **AI**: Google Generative AI SDK (Gemini 2.5 Flash)

### Frontend
- **UI Framework**: Bootstrap 5.3
- **JavaScript**: Vanilla JS (no React/Vue needed)
- **AJAX**: Fetch API for async requests

### Architecture
- **Pattern**: MVC (Model-View-Controller)
- **API**: RESTful JSON endpoints
- **Session**: Django session framework
- **File Storage**: Local media directory

***

## 🚀 Installation

### Prerequisites
- Python 3.12+
- pip
- Google Gemini API Key ([Get one here](https://ai.google.dev/))

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/material-analysis-dashboard.git
cd material-analysis-dashboard
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**requirements.txt**:
```
Django==4.2.7
pandas==2.1.3
numpy==1.26.2
matplotlib==3.8.2
seaborn==0.13.0
scipy==1.11.4
google-generativeai==0.3.2
openpyxl==3.1.2
```

### Step 4: Configure API Key
Edit `material_app/settings.py`:
```python
# Add at the bottom
GEMINI_API_KEY = 'YOUR_GEMINI_API_KEY_HERE'
```

### Step 5: Run Migrations
```bash
python manage.py migrate
```

### Step 6: Start Development Server
```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

***

## ⚙️ Configuration

### API Keys

**Get your Gemini API Key**:
1. Go to [Google AI Studio](https://ai.google.dev/)
2. Click "Get API Key"
3. Create new API key
4. Copy and paste into `settings.py`

### File Upload Settings

Default upload limit: **10MB**

To change, edit `settings.py`:
```python
FILE_UPLOAD_MAX_MEMORY_SIZE = 10485760  # 10MB in bytes
DATA_UPLOAD_MAX_MEMORY_SIZE = 10485760
```

### Media Storage

Files are stored in:
```
material_app/
└── media/
    ├── uploads/    # Uploaded Excel files
    ├── plots/      # Generated PNG images
    └── exports/    # CSV downloads
```

To change storage location:
```python
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'
```

***

## 📖 Usage

### Basic Workflow

1. **Upload Excel File**
   - Click "Browse" and select .xlsx file
   - File can have multiple sheets
   - Must contain numeric oxide columns

2. **Select Sheet**
   - Use dropdown to switch between sheets
   - Data refreshes automatically

3. **View Oxide Ranges**
   - See min/max/mean for all oxides
   - Table updates per sheet

4. **Classify Material**
   - Click "Classify Material"
   - Get rule-based classification (instant)
   - Get AI analysis (~3 seconds)

5. **Remove & Renormalize**
   - Select oxides to exclude
   - View before/after totals
   - Renormalize remaining to 100%
   - Download CSV

6. **Create XY Plot**
   - Choose sheet + column for X-axis
   - Choose sheet + column for Y-axis
   - Get scatter plot with trend line

7. **Analyze MnO Correlations**
   - Click "Analyze MnO"
   - View bar chart of all correlations
   - See scatter plots for strongest correlations

8. **Ask AI Questions**
   - Type natural language question
   - Get technical answer based on your data
   - Conversation history displayed

### Sample Questions for AI

- "What is the ideal firing temperature for this composition?"
- "What quality control issues should I monitor?"
- "How does this compare to standard slag compositions?"
- "What environmental concerns exist with this material?"

***

## 📁 Project Structure

```
material_app/
├── manage.py                      # Django CLI
├── requirements.txt               # Python dependencies
├── material_app/                  # Project settings
│   ├── __init__.py
│   ├── settings.py               # Configuration (add API key here)
│   ├── urls.py                   # Root URL routing
│   └── wsgi.py                   # WSGI config for deployment
├── analyzer/                      # Main application
│   ├── __init__.py
│   ├── apps.py                   # App configuration
│   ├── views.py                  # API endpoints (10+ views)
│   ├── urls.py                   # URL patterns
│   ├── services/                 # Business logic layer
│   │   ├── __init__.py
│   │   ├── analyzer.py          # Core analysis class
│   │   └── plots.py             # Matplotlib plotting functions
│   ├── templates/                # HTML templates
│   │   ├── home.html            # Landing page
│   │   └── dashboard.html       # Main dashboard (600+ lines)
│   └── static/                   # CSS/JS (optional)
├── media/                         # User uploads & generated files
│   ├── uploads/                  # Excel files
│   ├── plots/                    # PNG images
│   └── exports/                  # CSV files
└── db.sqlite3                    # Session storage (auto-generated)
```

***

## 🔌 API Documentation

### Base URL
```
http://localhost:8000/api/
```

### Endpoints

#### **1. Get Sheet Names**
```http
GET /api/sheets/
```
**Response**:
```json
{
  "sheets": ["Sheet1", "Sheet2"],
  "current": "Sheet1"
}
```

#### **2. Get Oxide Ranges**
```http
GET /api/ranges/
```
**Response**:
```json
{
  "data": [
    {
      "Oxide": "SiO2",
      "Min": "45.20",
      "Max": "62.34",
      "Mean": "51.31",
      "Range": "45.20 - 62.34"
    }
  ],
  "sheet": "Sheet1",
  "samples": 7
}
```

#### **3. Classify Material**
```http
GET /api/classify/
```
**Response**:
```json
{
  "rule_based": "SLAG",
  "ai_analysis": "This composition indicates...",
  "top_composition": [
    {"oxide": "SiO2", "value": "51.31"}
  ],
  "sheet": "Sheet1",
  "samples": 7
}
```

#### **4. Remove Oxides**
```http
POST /api/remove/
Content-Type: application/json
```
**Body**:
```json
{
  "exclude": ["Na2O", "MgO"]
}
```

#### **5. Create XY Plot**
```http
POST /api/xyplot/
Content-Type: application/json
```
**Body**:
```json
{
  "sheet1": "Sheet1",
  "col1": "SiO2",
  "sheet2": "Sheet2",
  "col2": "MnO"
}
```

#### **6. MnO Correlation**
```http
GET /api/mno/
```

#### **7. AI Insights**
```http
POST /api/insights/
Content-Type: application/json
```
**Body**:
```json
{
  "question": "What processing temperature do you recommend?"
}
```

### Authentication
No authentication required (session-based)

### Rate Limits
- Gemini API: 60 requests/minute
- Local endpoints: Unlimited

***

## 📸 Screenshots

### 1. Landing Page
![Landing Page](screenshotsth drag-drop support*

### 2. Oxide Ranges

*Statistical summary table with min/max/mean*

### 3. AI Classification

*Rule-based + Gemini AI classification side-by-side*

### 4. XY Plot
![XY Plot](screenshots/nd line and R² value*

### 5. MnO Correlation
![MnO Correlation](screenshots/mnorongest correlations*

### 6. AI Insights
![AI Insights](screenshots/insights.pngresponses*

***

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

### 1. Fork the Repository
Click "Fork" at the top right

### 2. Clone Your Fork
```bash
git clone https://github.com/yourusername/material-analysis-dashboard.git
```

### 3. Create Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 4. Make Changes
- Follow PEP 8 style guide
- Add docstrings to functions
- Test thoroughly

### 5. Commit Changes
```bash
git commit -m "Add: your feature description"
```

### 6. Push to Fork
```bash
git push origin feature/your-feature-name
```

### 7. Open Pull Request
- Describe changes clearly
- Reference any issues
- Wait for review

### Contribution Ideas
- Add support for CSV files
- Implement user authentication
- Add PDF report export
- Create more visualization types
- Support additional AI models (Claude, GPT-4)
- Add database storage option
- Implement batch processing

***

## 🧪 Testing

Run tests (when implemented):
```bash
python manage.py test
```

Manual testing checklist:
- [ ] Upload valid .xlsx file
- [ ] Upload invalid file (should error)
- [ ] Switch between sheets
- [ ] View oxide ranges
- [ ] Classify material (rule-based)
- [ ] Classify material (AI - requires internet)
- [ ] Remove oxides
- [ ] Renormalize data
- [ ] Download CSV
- [ ] Create XY plot
- [ ] Analyze MnO correlations
- [ ] Ask AI question

***

## 🐛 Known Issues

- Large files (>50MB) may timeout
- Gemini API occasionally returns 429 (rate limit) - retry after 1 minute
- Matplotlib warnings in console (cosmetic only)
- Session expires after 2 weeks of inactivity

### Reporting Bugs
Open an issue with:
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)
- Browser & OS version

***

## 📜 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2025 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

***

## 🙏 Acknowledgments

- **Google Gemini Team** for the powerful AI API
- **Django Community** for the excellent web framework
- **Pandas/NumPy Teams** for data processing libraries
- **Matplotlib Developers** for visualization tools
- **Materials Science Community** for domain knowledge

**Project Link**: [https://github.com/yourusername/material-analysis-dashboard](https://github.com/yourusername/material-analysis-dashboard)

### Planned Features (v2.0)
- [ ] User authentication & saved analyses
- [ ] PostgreSQL database support
- [ ] Docker containerization
- [ ] Cloud deployment (AWS/GCP)
- [ ] PDF report generation
- [ ] Email notifications
- [ ] Batch file processing
- [ ] Advanced statistical tests (ANOVA, t-test)
- [ ] Machine learning predictions
- [ ] Real-time collaboration



## 📝 Changelog

### v1.0.0 (2025-10-19)
- ✨ Initial release
- ✅ Oxide range analysis
- ✅ Material classification (rule-based + AI)
- ✅ Data manipulation (remove & renormalize)
- ✅ XY scatter plots
- ✅ MnO correlation analysis
- ✅ AI-powered insights chat
- ✅ Multi-sheet support
- ✅ CSV export

***

- Add actual screenshots to a `screenshots/` folder

This README will make your project look professional and help others understand, use, and contribute to it! 🚀
