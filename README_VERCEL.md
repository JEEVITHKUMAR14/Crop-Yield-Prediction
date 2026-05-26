# 🌾 Crop Yield Prediction - AgriML

A machine learning-powered web application for predicting crop yields based on agricultural parameters.

## Features

✨ **Beautiful Agricultural Theme** with smooth animations
🤖 **Machine Learning Predictions** using Decision Tree Regressor
🌍 **Global Coverage** with 50+ countries
🌾 **Multiple Crops** - Rice, Maize, Wheat, Cotton, Sugarcane, Potato, Soybean
📊 **Accurate Forecasting** based on climate and environmental factors

## Tech Stack

- **Backend**: Flask 3.1.3
- **ML Framework**: scikit-learn 1.8.0
- **Data Processing**: NumPy, Pandas
- **Frontend**: Bootstrap 5, Custom CSS with animations
- **Deployment**: Vercel

## Installation

### Local Development

1. **Clone the repository**
```bash
git clone <repository-url>
cd Crop_Yield_Prediction-Using-ML-main
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run locally**
```bash
python app.py
```

Visit `http://localhost:5000` in your browser

## Deployment on Vercel

### Prerequisites
- Vercel account (free at https://vercel.com)
- Git repository (GitHub, GitLab, or Bitbucket)

### Steps

1. **Push code to Git repository**
```bash
git init
git add .
git commit -m "Initial commit"
git push origin main
```

2. **Connect to Vercel**
   - Go to https://vercel.com/dashboard
   - Click "New Project"
   - Import your Git repository
   - Select "Other" as framework (not Next.js)

3. **Configure Vercel Settings**
   - **Build Command**: Leave empty (not needed for serverless)
   - **Output Directory**: Leave empty
   - **Root Directory**: (leave default)
   - Click "Deploy"

4. **Environment Variables** (if needed)
   - No additional environment variables required for this project

### Important Notes

⚠️ **Model Files**: Make sure `dtr.pkl` and `preprocessor.pkl` are in the root directory
⚠️ **Templates Folder**: Must be included in the repository
⚠️ **Python Version**: Vercel supports Python 3.9+

## Project Structure

```
.
├── api/
│   └── index.py           # Vercel serverless endpoint
├── templates/
│   └── index.html         # Frontend with animations
├── app.py                 # Local development app
├── dtr.pkl                # Decision Tree model
├── preprocessor.pkl       # Data preprocessor
├── requirements.txt       # Python dependencies
├── vercel.json            # Vercel configuration
└── yield_df.csv          # Training dataset (optional)
```

## Input Parameters

- **Year**: 1990-2100
- **Temperature**: Annual average in °C
- **Rainfall**: Annual rainfall in mm
- **Pesticides**: Amount used in tonnes
- **Region/Country**: 50+ countries with flags
- **Crop Type**: 7 major crop types

## Output

Predicted crop yield in **tonnes per hectare (t/ha)**

## API Endpoint

### POST /predict

**Request Body** (form-data):
```
Year: 2023
average_rain_fall_mm_per_year: 1200
pesticides_tonnes: 5.2
avg_temp: 25.5
Area: India
Item: Rice
```

**Response**:
```html
Returns HTML with prediction displayed
```

## Model Information

- **Algorithm**: Decision Tree Regressor
- **Training Data**: FAO Agricultural Production Dataset
- **Features**: Year, Rainfall, Pesticides, Temperature, Region, Crop Type
- **Target**: Crop Yield (tonnes/hectare)

## Troubleshooting

### Model Loading Error
- Ensure `dtr.pkl` and `preprocessor.pkl` are in the root directory
- Check file paths in `api/index.py` and `app.py`

### Template Not Found
- Verify `templates` folder exists in root
- Check `index.html` is in the templates folder

### Deployment Issues
- Ensure all files are committed to Git
- Check Vercel build logs for errors
- Verify Python dependencies in `requirements.txt`

## Performance

- Average prediction time: < 100ms
- Model accuracy: Varies by crop/region
- Scalable via Vercel serverless functions

## Future Enhancements

- 📈 Real-time weather API integration
- 🌦️ Historical trend analysis
- 📱 Mobile app version
- 🔐 User authentication
- 💾 Prediction history tracking

## License

MIT License - feel free to use this project

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review Vercel documentation: https://vercel.com/docs
3. Check Flask documentation: https://flask.palletsprojects.com/

---

**Happy Farming! 🌾🚜**
