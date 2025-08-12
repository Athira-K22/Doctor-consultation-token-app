"""
Token System Management Model
"""
from datetime import datetime
from typing import Set, Dict, List, Optional, Tuple


class TokenSystem:
    """Manages token issuance, tracking, and consultation flow"""
    
    def __init__(self):
        self.tokens_issued = 20  # Start with 20 tokens already issued
        self.tokens_present: Set[int] = set()
        self.current_token: Optional[int] = None
        self.token_times: Dict[int, List[Optional[datetime]]] = {}  # token: [start_time, end_time]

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

    def get_not_arrived_tokens(self) -> List[int]:
        """Get list of tokens that haven't checked in yet"""
        return [t for t in range(1, self.tokens_issued + 1) if t not in self.tokens_present]

    def get_queue_status(self) -> Dict[str, any]:
        """Get comprehensive queue status"""
        return {
            "tokens_issued": self.tokens_issued,
            "tokens_present": sorted(list(self.tokens_present)),
            "tokens_not_arrived": self.get_not_arrived_tokens(),
            "current_token": self.current_token,
            "completed_consultations": len([t for t, times in self.token_times.items() 
                                          if len(times) == 2 and times[1] is not None])
        }
