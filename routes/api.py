from flask import Blueprint, request, jsonify
from services.fatigue_control import process_new_alert
from models.alert import Alert
from models.database import db
from datetime import datetime, timedelta

api_bp = Blueprint('api', __name__)

@api_bp.route('/alerts/report', methods=['POST'])
def report_alert():
    data = request.json
    
    # In a real app, you would get user_id from current_user
    # user_id = current_user.id if current_user.is_authenticated else None
    user_id = 1 # Dummy user ID for now
    
    disaster_type = data.get('type')
    severity = data.get('severity')
    location_name = data.get('location')
    lat = data.get('lat')
    lng = data.get('lng')
    
    if not all([disaster_type, severity, location_name]):
        return jsonify({'error': 'Missing required fields'}), 400
        
    alert, is_suppressed = process_new_alert(
        disaster_type=disaster_type,
        severity=severity,
        location_name=location_name,
        latitude=lat,
        longitude=lng,
        user_id=user_id
    )
    
    return jsonify({
        'success': True,
        'message': 'Alert submitted successfully',
        'is_suppressed': is_suppressed,
        'alert': alert.to_dict()
    }), 201

@api_bp.route('/alerts/active', methods=['GET'])
def get_active_alerts():
    # Fetch alerts from the last 24 hours that are NOT suppressed
    time_threshold = datetime.utcnow() - timedelta(hours=24)
    alerts = Alert.query.filter(
        Alert.timestamp >= time_threshold,
        Alert.status == 'active'
    ).all()
    
    return jsonify([alert.to_dict() for alert in alerts])

@api_bp.route('/alerts/stats', methods=['GET'])
def get_alert_stats():
    time_threshold = datetime.utcnow() - timedelta(hours=24)
    
    active_count = Alert.query.filter(
        Alert.timestamp >= time_threshold,
        Alert.status == 'active'
    ).count()
    
    suppressed_count = Alert.query.filter(
        Alert.timestamp >= time_threshold,
        Alert.status == 'suppressed'
    ).count()
    
    return jsonify({
        'active': active_count,
        'suppressed': suppressed_count
    })

@api_bp.route('/alerts/<int:alert_id>', methods=['DELETE'])
def delete_alert(alert_id):
    alert = Alert.query.get(alert_id)
    if not alert:
        return jsonify({'error': 'Alert not found'}), 404
        
    db.session.delete(alert)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Alert deleted successfully'})
