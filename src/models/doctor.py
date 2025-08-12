"""
Doctor Status Management Model
"""
from datetime import datetime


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
