# KBTU Transaction Analytics

A full-stack web application for analyzing transaction data from Kazakhstan with AI-powered recommendations.

## Features

### Frontend (React + TypeScript + Material UI)
- 📊 **Interactive Dashboard** with visualizations:
  - Revenue trends over time (line and bar charts)
  - Customer retention by segments (cohort analysis)
  - Channel comparison (Kaspi QR, marketplace, social media)
  - ROI metrics by source
  - Revenue forecasts with confidence intervals
- 🤖 **AI Chat Bot** for data questions and recommendations
- 📁 **CSV File Upload** for transactional data
- 🎨 Modern responsive UI with Material UI
- 📈 Interactive charts with Recharts

### Backend (FastAPI + RAG)
- **RAG Pipeline**: LangChain + ChromaDB for context-aware AI responses
- **Financial Analytics**: Revenue trends, channel comparison, retention analysis
- **Predictive Models**: Transaction volume forecasting, cancellation prediction, suspicious transaction detection
- **AI-Powered Insights**: GPT-4/DeepSeek based analysis with strict dataset grounding
- **Production-Ready**: Modular architecture, error handling, comprehensive API

## Tech Stack

### Frontend
- **React 18** + **TypeScript**
- **Vite** - build tool
- **Material UI (MUI)** - UI components
- **Recharts** - interactive charts
- **Axios** - HTTP client
- **React Dropzone** - file upload

### Backend
- **FastAPI** - Python web framework
- **LangChain** - LLM orchestration
- **ChromaDB** - vector database
- **OpenAI/DeepSeek** - LLM and embeddings
- **Pandas** - data processing
- **Scikit-learn** - predictive models

## Installation & Setup

### Prerequisites
- Node.js 18+
- Python 3.9+
- npm or yarn
- pip

### Frontend Setup

1. Install dependencies:
```bash
npm install
```

2. Create `.env` file in the root directory:
```env
VITE_API_URL=http://localhost:8000
```

3. Run development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

4. Build for production:
```bash
npm run build
```

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file from example:
```bash
cp env.example .env
```

4. Configure `.env` with your API keys:

**For DeepSeek:**
```env
API_KEY=sk-your-deepseek-key
API_BASE_URL=https://api.deepseek.com
LLM_MODEL=deepseek-chat
EMBEDDING_MODEL=text-embedding-3-small
```

**For OpenAI:**
```env
API_KEY=sk-your-openai-key
# Leave API_BASE_URL empty for OpenAI
LLM_MODEL=gpt-4-turbo-preview
EMBEDDING_MODEL=text-embedding-3-small
```

5. Ensure your CSV file is in `backend/data/` folder (or update `DATA_FILE` in `.env`)

6. Run the server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`
- API Documentation: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

## API Endpoints

### Question Answering
- `POST /ask` - Ask questions about financial data using RAG

### Analytics
- `POST /analytics/revenue` - Revenue trends and city/channel performance
- `POST /analytics/channels` - Channel performance comparison
- `POST /analytics/retention` - Customer retention analysis

### Predictions
- `POST /predict/transactions` - Forecast transaction volume and revenue
- `POST /predict/cancellation` - Predict cancellation probability
- `POST /predict/suspicious` - Detect suspicious/anomalous transactions

### Frontend API
- `POST /api/upload` - Upload CSV file
- `GET /api/analytics` - Get analytics
- `GET /api/forecasts` - Get forecasts
- `GET /api/anomalies` - Get anomalies
- `GET /api/recommendations` - Get recommendations
- `POST /api/chat` - Send message to AI chat bot

## Project Structure

```
.
├── src/                    # Frontend React app
│   ├── components/         # React components
│   │   ├── charts/        # Chart components
│   │   ├── AIChatBot.tsx  # AI chat bot
│   │   ├── Dashboard.tsx  # Main dashboard
│   │   └── ...
│   ├── services/          # API services
│   ├── types/             # TypeScript types
│   └── utils/             # Utilities
├── backend/               # Backend FastAPI app
│   ├── main.py           # FastAPI entry point
│   ├── config/           # Configuration
│   ├── data/             # Data files
│   ├── models/           # Pydantic schemas
│   ├── rag/              # RAG pipeline
│   ├── routers/          # API routes
│   └── services/         # Business logic
├── package.json          # Frontend dependencies
└── README.md            # This file
```

## How It Works

### RAG Pipeline
1. **Data Loading**: CSV is loaded and preprocessed
2. **Embedding**: Each transaction row is converted to text and embedded
3. **Vector Store**: Embeddings stored in ChromaDB (persistent)
4. **Retrieval**: User queries retrieve top-K similar transactions
5. **Generation**: LLM generates answers using retrieved context
6. **Grounding**: System prompt enforces strict dataset adherence

### Predictive Models
- **Transaction Volume**: Time series analysis with trend detection
- **Cancellation Risk**: Random Forest classifier on transaction features
- **Suspicious Detection**: Isolation Forest for anomaly detection

## Data Format

The application expects CSV files with transactional data. The backend processes the data and provides analytics through the API.

## Features

- ✅ Fully typed with TypeScript
- ✅ Responsive design for mobile devices
- ✅ Interactive charts with type switching
- ✅ AI chat bot with message history
- ✅ Error handling and loading states
- ✅ Modern UI with gradients and animations
- ✅ Optimized performance
- ✅ Production-ready backend architecture

## Notes

- First backend run will create the vectorstore (may take a few minutes for large datasets)
- Vectorstore is persistent - subsequent runs are faster
- Set `TEMPERATURE=0.0` for deterministic responses
- Adjust `RAG_TOP_K` to control context size

## License

MIT
