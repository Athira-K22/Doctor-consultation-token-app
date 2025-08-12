"""
API Routes for Doctor Consultation Token System
"""
from fastapi import APIRouter, Request
from ..models.doctor import DoctorStatus
from ..models.token_system import TokenSystem
from ..models.consultation_stats import ConsultationStats

router = APIRouter()

# Initialize system components
doctor = DoctorStatus()
doctor.start()  # Start the doctor as Available by default
tokens = TokenSystem()
stats = ConsultationStats(tokens)


@router.get("/status")
def get_status():
    """Get current system status including doctor and token information"""
    return {
        "doctor_status": doctor.status_str(),
        "current_token": tokens.current_token,
        "tokens_issued": tokens.tokens_issued,
        "tokens_present": sorted(list(tokens.tokens_present)),
        "tokens_not_arrived": tokens.get_not_arrived_tokens(),
        "avg_consult_time": str(stats.avg_consult_time()),
        "statistics": stats.get_statistics()
    }


@router.post("/doctor/start")
def doctor_start():
    """Start doctor availability"""
    doctor.start()
    return {"ok": True, "status": doctor.status_str()}


@router.post("/doctor/away")
async def doctor_away(request: Request):
    """Mark doctor as away with reason"""
    data = await request.json()
    reason = data.get('reason', 'Away')
    doctor.go_away(reason)
    return {"ok": True, "status": doctor.status_str()}


@router.post("/doctor/back")
def doctor_back():
    """Mark doctor as back and available"""
    doctor.come_back()
    return {"ok": True, "status": doctor.status_str()}


@router.post("/token/issue")
def issue_token():
    """Issue a new token"""
    token = tokens.issue_token()
    return {
        "token": token, 
        "estimated_wait": stats.est_wait_time(token),
        "position_in_queue": len(tokens.tokens_present) + 1
    }


@router.post("/token/arrive/{token}")
def token_arrive(token: int):
    """Mark a token holder as present/checked-in"""
    tokens.mark_present(token)
    return {
        "ok": True, 
        "message": f"Token {token} checked in successfully",
        "position": sorted(list(tokens.tokens_present)).index(token) + 1
    }


@router.post("/token/not-arrived/{token}")
def token_not_arrived(token: int):
    """Mark a token holder as not arrived"""
    tokens.mark_not_arrived(token)
    return {"ok": True, "message": f"Token {token} marked as not arrived"}


@router.post("/consult/start/{token}")
def consult_start(token: int):
    """Start consultation for a token"""
    tokens.start_consultation(token)
    return {"ok": True, "message": f"Consultation started for token {token}"}


@router.post("/consult/end/{token}")
def consult_end(token: int):
    """End consultation for a token"""
    tokens.end_consultation(token)
    return {"ok": True, "message": f"Consultation ended for token {token}"}


@router.get("/statistics")
def get_statistics():
    """Get detailed consultation statistics"""
    return stats.get_statistics()


@router.get("/queue")
def get_queue_status():
    """Get current queue status"""
    return tokens.get_queue_status()
