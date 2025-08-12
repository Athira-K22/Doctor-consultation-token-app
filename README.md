# Doctor Consultation Token Management System

A comprehensive web-based token management system designed to organize and streamline the doctor consultation process. This system provides patients with real-time updates and transparency about their place in the queue and the doctor's status.

## 🏥 Features

### For Patients

- **Token Booking**: Easy online token booking system
- **Real-time Queue Status**: Live updates on queue position and wait times
- **Check-in System**: Digital check-in when arriving at the clinic
- **Wait Time Estimation**: AI-powered wait time predictions based on consultation history
- **Multiple Specialties**: Support for different medical departments

### For Doctors

- **Status Management**: Control availability status (Available/Away/Not Started)
- **Queue Overview**: Complete view of patient queue and consultation progress
- **Consultation Tracking**: Start/end consultation with automatic time tracking
- **Analytics**: Consultation statistics and performance metrics

### System Features

- **Dynamic Token Generation**: Starts with 20 tokens, expands as needed (21, 22, 23...)
- **Real-time Updates**: Live status updates without page refresh
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **RESTful API**: Clean API for integration with other systems

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/Athira-K22/Doctor-consultation-token-app.git
   cd Doctor-consultation-token-app
   ```

2. **Create virtual environment** (recommended)

   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   ```bash
   # Copy the example environment file
   cp .env.example .env

   # Edit .env file with your configurations
   ```

5. **Run the application**

   ```bash
   # Option 1: Using the main script
   python main.py

   # Option 2: Using uvicorn directly
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

6. **Access the application**
   - Open your browser and go to: `http://localhost:8000`
   - The application will automatically redirect to the homepage

## 📁 Project Structure

```
Doctor-consultation-token-app/
│
├── src/                          # Source code directory
│   ├── models/                   # Data models
│   │   ├── __init__.py
│   │   ├── doctor.py            # Doctor status management
│   │   ├── token_system.py      # Token issuance and tracking
│   │   └── consultation_stats.py # Statistics and analytics
│   │
│   ├── routes/                   # API route handlers
│   │   ├── __init__.py
│   │   └── api_routes.py        # All API endpoints
│   │
│   └── main.py                  # FastAPI application entry point
│
├── static/                       # Frontend assets
│   ├── index.html               # Homepage
│   ├── book-token.html          # Token booking page
│   ├── booking-flow.html        # Specialty selection
│   ├── patient-dashboard.html   # Patient queue view
│   ├── doctor-dashboard.html    # Doctor control panel
│   └── icons/                   # Medical specialty icons
│
├── main.py                      # Legacy main file (for compatibility)
├── requirements.txt             # Python dependencies
├── .env.example                # Environment variables template
├── .gitignore                  # Git ignore rules
└── README.md                   # Project documentation
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# Application Settings
APP_NAME="Doctor Consultation Token System"
APP_VERSION="1.0.0"
INITIAL_TOKENS=20

# CORS Settings
CORS_ORIGINS=["http://localhost:3000", "http://127.0.0.1:8000"]

# Database (if you plan to add persistence)
# DATABASE_URL=sqlite:///./tokens.db
```

## 📖 API Documentation

Once the server is running, visit:

- **Interactive API Docs**: `http://localhost:8000/docs`
- **Alternative API Docs**: `http://localhost:8000/redoc`

### Key API Endpoints

| Method | Endpoint                    | Description                 |
| ------ | --------------------------- | --------------------------- |
| GET    | `/api/status`               | Get current system status   |
| POST   | `/api/token/issue`          | Issue a new token           |
| POST   | `/api/token/arrive/{token}` | Mark token as checked-in    |
| POST   | `/api/doctor/start`         | Start doctor availability   |
| POST   | `/api/doctor/away`          | Mark doctor as away         |
| GET    | `/api/statistics`           | Get consultation statistics |

## 🎯 Usage Guide

### For Patients

1. **Book a Token**

   - Visit the homepage
   - Click "Book Token"
   - Select your medical specialty
   - Receive your token number

2. **Check Queue Status**

   - Go to "Patient Dashboard"
   - View real-time queue updates
   - See your position and estimated wait time

3. **Check-in**
   - When you arrive, use the check-in feature
   - Your status will update to "Checked In"

### For Doctors

1. **Start Your Session**

   - Access the "Doctor Dashboard"
   - Click "Start Consultation" to begin

2. **Manage Consultations**
   - Start consultations for each patient
   - Mark consultations as complete
   - Take breaks by marking yourself as "Away"

## 🛠️ Development

### Running in Development Mode

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run with hot reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Adding New Features

1. **Models**: Add new data models in `src/models/`
2. **Routes**: Add new API endpoints in `src/routes/`
3. **Frontend**: Add new pages in `static/`

## 🧪 Testing

```bash
# Run tests (when test suite is available)
python -m pytest

# Run with coverage
python -m pytest --cov=src
```

## 🚀 Deployment

### Using Docker

```bash
# Build the image
docker build -t doctor-token-app .

# Run the container
docker run -p 8000:8000 doctor-token-app
```

### Manual Deployment

1. Set up a production server (Ubuntu/CentOS)
2. Install Python 3.8+
3. Clone the repository
4. Install dependencies
5. Configure environment variables
6. Use a process manager like systemd or supervisor
7. Set up a reverse proxy with nginx

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Athira K** - [@Athira-K22](https://github.com/Athira-K22)

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Frontend styling inspired by modern healthcare UX
- Icons from various medical icon libraries

## 📞 Support

If you have any questions or need help with setup:

1. Check the [Issues](https://github.com/Athira-K22/Doctor-consultation-token-app/issues) page
2. Create a new issue with detailed description
3. Contact the maintainer

---

## 📊 System Status

- ✅ Token Management System
- ✅ Doctor Status Control
- ✅ Real-time Queue Updates
- ✅ Wait Time Estimation
- ✅ Responsive Design
- ✅ RESTful API
- 🔄 Database Integration (planned)
- 🔄 User Authentication (planned)
- 🔄 SMS Notifications (planned)Doctor-consultation-token-app
  Organize and streamline the doctor consultation process, providing patients with real-time updates and transparency about their place in the queue and the doctor’s status.
