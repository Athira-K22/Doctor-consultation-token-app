"""
Consultation Statistics and Analytics Model
"""
from datetime import datetime, timedelta
from typing import List, Optional
from .token_system import TokenSystem


class ConsultationStats:
    """Manages consultation statistics and wait time predictions"""
    
    def __init__(self, token_system: TokenSystem):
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

    def get_statistics(self) -> dict:
        """Get comprehensive consultation statistics"""
        total_completed = len([t for t, times in self.token_system.token_times.items() 
                              if len(times) == 2 and times[1] is not None])
        
        avg_time = self.avg_consult_time()
        
        return {
            "total_tokens_issued": self.token_system.tokens_issued,
            "total_completed": total_completed,
            "tokens_in_queue": len(self.token_system.tokens_present),
            "average_consultation_time": str(avg_time),
            "current_token": self.token_system.current_token
        }
