"""
Doctor Consultation Token Management System - Main Application
Simplified structure for easy deployment and maintenance
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from datetime import datetime, timedelta

app = FastAPI(
    title="Doctor Consultation Token System",
    description="A system to manage doctor consultation tokens and queue",
    version="1.0.0"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class DoctorStatus:
    """Manages doctor availability status and schedule"""
    
    def __init__(self):
        self.status = 'Not Started'  # Not Started, Available, Away
        self.started_at = None
        self.away_reason = ''

    def start(self):
        """Mark doctor as available and record start time"""
        self.status = 'Available'
        self.started_at = datetime.now()
        self.away_reason = ''

    def go_away(self, reason: str):
        """Mark doctor as away with reason"""
        self.status = 'Away'
        self.away_reason = reason

    def come_back(self):
        """Mark doctor as available again"""
        self.status = 'Available'
        self.away_reason = ''

    def status_str(self) -> str:
        """Get formatted status string for display"""
        if self.status == 'Available' and self.started_at:
            return f"Available (Started at {self.started_at.strftime('%H:%M')})"
        elif self.status == 'Away':
            return f"Away ({self.away_reason})"
        else:
            return self.status

class TokenSystem:
    """Manages token issuance, tracking, and consultation flow"""
    
    def __init__(self):
        self.tokens_issued = 20  # Start with 20 tokens already issued
        self.tokens_present = set()
        self.current_token = None
        self.token_times = {}  # token: [start_time, end_time]

    def issue_token(self) -> int:
        """Issue a new token and return token number"""
        self.tokens_issued += 1
        return self.tokens_issued

    def mark_present(self, token: int):
        """Mark a token holder as present/checked-in"""
        self.tokens_present.add(token)

    def mark_not_arrived(self, token: int):
        """Mark a token holder as not arrived"""
        self.tokens_present.discard(token)

    def start_consultation(self, token: int):
        """Start consultation for a token"""
        self.current_token = token
        self.token_times[token] = [datetime.now(), None]

    def end_consultation(self, token: int):
        """End consultation for a token"""
        if token in self.token_times:
            self.token_times[token][1] = datetime.now()
        self.current_token = None

    def get_not_arrived_tokens(self):
        """Get list of tokens that haven't checked in yet"""
        return [t for t in range(1, self.tokens_issued + 1) if t not in self.tokens_present]

class ConsultationStats:
    """Manages consultation statistics and wait time predictions"""
    
    def __init__(self, token_system):
        self.token_system = token_system

    def avg_consult_time(self) -> timedelta:
        """Calculate average consultation time from completed consultations"""
        completed_times = []
        
        for token, times in self.token_system.token_times.items():
            if len(times) == 2 and times[0] and times[1]:
                duration = times[1] - times[0]
                completed_times.append(duration.total_seconds())
        
        if completed_times:
            avg_seconds = sum(completed_times) / len(completed_times)
            return timedelta(seconds=int(avg_seconds))
        
        return timedelta(minutes=0)

    def est_wait_time(self, token: int) -> str:
        """Estimate wait time for a given token"""
        avg_time = self.avg_consult_time()
        
        if avg_time.total_seconds() == 0:
            return 'Unknown - No consultation data yet'
        
        # Count tokens ahead in the queue
        tokens_ahead = [t for t in self.token_system.tokens_present if t < token]
        estimated_wait = avg_time * len(tokens_ahead)
        
        # Format the time nicely
        total_minutes = int(estimated_wait.total_seconds() / 60)
        if total_minutes < 60:
            return f"{total_minutes} minutes"
        else:
            hours = total_minutes // 60
            minutes = total_minutes % 60
            return f"{hours}h {minutes}m"

# Initialize system components
doctor = DoctorStatus()
doctor.start()  # Start the doctor as Available by default
tokens = TokenSystem()
stats = ConsultationStats(tokens)

@app.get("/")
def read_root():
    """Redirect to homepage"""
    return RedirectResponse(url="/static/index.html")

@app.get("/status")
def get_status():
    """Get current system status including doctor and token information"""
    return {
        "doctor_status": doctor.status_str(),
        "current_token": tokens.current_token,
        "tokens_issued": tokens.tokens_issued,
        "tokens_present": sorted(list(tokens.tokens_present)),
        "tokens_not_arrived": tokens.get_not_arrived_tokens(),
        "avg_consult_time": str(stats.avg_consult_time()),
    }

@app.post("/doctor/start")
def doctor_start():
    """Start doctor availability"""
    doctor.start()
    return {"ok": True, "status": doctor.status_str()}

@app.post("/doctor/away")
async def doctor_away(request: Request):
    """Mark doctor as away with reason"""
    data = await request.json()
    reason = data.get('reason', 'Away')
    doctor.go_away(reason)
    return {"ok": True, "status": doctor.status_str()}

@app.post("/doctor/back")
def doctor_back():
    """Mark doctor as back and available"""
    doctor.come_back()
    return {"ok": True, "status": doctor.status_str()}

@app.post("/token/issue")
def issue_token():
    """Issue a new token"""
    token = tokens.issue_token()
    return {
        "token": token, 
        "estimated_wait": stats.est_wait_time(token),
        "position_in_queue": len(tokens.tokens_present) + 1
    }

@app.post("/token/arrive/{token}")
def token_arrive(token: int):
    """Mark a token holder as present/checked-in"""
    tokens.mark_present(token)
    return {
        "ok": True, 
        "message": f"Token {token} checked in successfully",
        "position": sorted(list(tokens.tokens_present)).index(token) + 1 if token in tokens.tokens_present else 0
    }

@app.post("/token/not-arrived/{token}")
def token_not_arrived(token: int):
    """Mark a token holder as not arrived"""
    tokens.mark_not_arrived(token)
    return {"ok": True, "message": f"Token {token} marked as not arrived"}

@app.post("/consult/start/{token}")
def consult_start(token: int):
    """Start consultation for a token"""
    tokens.start_consultation(token)
    return {"ok": True, "message": f"Consultation started for token {token}"}

@app.post("/consult/end/{token}")
def consult_end(token: int):
    """End consultation for a token"""
    tokens.end_consultation(token)
    return {"ok": True, "message": f"Consultation ended for token {token}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
