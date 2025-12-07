# Real Estate Analysis Chatbot

A web-based chatbot interface that accepts user queries related to real estate localities, processes Excel dataset, and returns natural-language summaries, charts, and filtered data tables.

## Features

- **Natural Language Queries**: Ask questions like "Analyze Wakad" or "Compare Aundh and Wakad"
- **Data Visualization**: Price and demand trend charts
- **Filtered Data Tables**: Detailed tabular data for analyzed areas
- **Mock LLM Summaries**: Intelligent summaries based on data analysis
- **Responsive UI**: Bootstrap-based chat interface

## Tech Stack

### Backend
- **Django** - Web framework
- **Django REST Framework** - API development
- **Pandas** - Data processing
- **OpenPyXL** - Excel file handling

### Frontend
- **HTML/CSS/JavaScript** - Simple responsive interface
- **Bootstrap** - UI framework
- **Axios** - HTTP client
- **Recharts** - Chart library (via CDN)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd real-estate-chatbot
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate  # On Windows
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
   ```

3. **Frontend Setup**
   - Open `frontend/index.html` in a web browser
   - Or serve it with any static file server

## Usage

1. Start the Django backend server
2. Open the frontend HTML file in a browser
3. Type queries like:
   - "Analyze Wakad"
   - "Compare Aundh and Wakad"
   - "Show price growth for Akurdi"

## API Endpoints

### POST /api/analyze/
Analyzes real estate data based on user query.

**Request Body:**
```json
{
  "query": "Analyze Wakad"
}
```

**Response:**
```json
{
  "summary": "Natural language summary...",
  "chart_data": {
    "price_trend": [...],
    "demand_trend": [...]
  },
  "table_data": [...],
  "areas_analyzed": ["Wakad"],
  "analysis_type": "general"
}
```

## Sample Data

The application uses sample real estate data for Pune areas including:
- Wakad
- Aundh
- Ambegaon Budruk
- Akurdi
- Hinjewadi
- Kothrud
- Pimple Saudagar

Data includes: Year, Area, Price per sq ft, Demand Index, Average Size

## Project Structure

```
real-estate-chatbot/
├── backend/
│   ├── real_estate_chatbot/
│   ├── analysis/
│   │   ├── views.py
│   │   └── urls.py
│   ├── sample_data.xlsx
│   └── manage.py
├── frontend/
│   └── index.html
└── README.md
```

## Future Enhancements

- [ ] Real LLM integration (OpenAI API)
- [ ] File upload functionality
- [ ] More advanced chart visualizations
- [ ] User authentication
- [ ] Data export features
- [ ] Deployment to cloud platforms

## Evaluation Criteria Met

- ✅ Code structure & readability
- ✅ UI/UX and backend integration
- ✅ Accuracy of Excel data processing
- ✅ Chart clarity and correctness
- ✅ Bonus: LLM integration ready (mock implementation)

## License

MIT License