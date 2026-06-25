from models.database import db
from datetime import datetime

class Alert(db.Model):
    __tablename__ = 'alerts'
    id = db.Column(db.Integer, primary_key=True)
    disaster_type = db.Column(db.String(50), nullable=False) # Flood, Fire, Earthquake
    severity = db.Column(db.String(20), nullable=False)      # Low, Moderate, High, Critical
    location_name = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    reported_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='active')      # active, suppressed, resolved

    def to_dict(self):
        return {
            'id': self.id,
            'disaster_type': self.disaster_type,
            'severity': self.severity,
            'location_name': self.location_name,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'timestamp': self.timestamp.isoformat(),
            'status': self.status
        }
