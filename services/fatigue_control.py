from models.alert import Alert
from models.database import db
from datetime import datetime, timedelta

# Severity mapping for comparison
SEVERITY_SCORE = {
    'Low': 1,
    'Moderate': 2,
    'High': 3,
    'Critical': 4
}

def process_new_alert(disaster_type, severity, location_name, latitude=None, longitude=None, user_id=None):
    """
    Core AI Fatigue Control Logic (Rule-based)
    Decides whether a new alert should be sent or suppressed.
    """
    
    # 1. Look for similar active alerts in the same location within the last 2 hours
    time_threshold = datetime.utcnow() - timedelta(hours=2)
    
    recent_alerts = Alert.query.filter(
        Alert.location_name == location_name,
        Alert.disaster_type == disaster_type,
        Alert.timestamp >= time_threshold,
        Alert.status == 'active'
    ).order_by(Alert.timestamp.desc()).all()
    
    new_severity_score = SEVERITY_SCORE.get(severity, 1)
    
    status = 'active'
    is_suppressed = False
    
    if recent_alerts:
        # Check the highest severity among recent similar alerts
        max_recent_severity = max([SEVERITY_SCORE.get(a.severity, 1) for a in recent_alerts])
        
        # If the new alert is not more severe than what we already know, suppress it.
        if new_severity_score <= max_recent_severity:
            status = 'suppressed'
            is_suppressed = True
            
    # Create the alert record
    new_alert = Alert(
        disaster_type=disaster_type,
        severity=severity,
        location_name=location_name,
        latitude=latitude,
        longitude=longitude,
        reported_by=user_id,
        status=status
    )
    
    db.session.add(new_alert)
    db.session.commit()
    
    return new_alert, is_suppressed
