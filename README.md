## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Welcome message |
| `/hello` | GET | Returns hello message |
| `/hello/<name>` | GET | Returns personalized hello |
| `/health` | GET | Health check |

## Development

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
