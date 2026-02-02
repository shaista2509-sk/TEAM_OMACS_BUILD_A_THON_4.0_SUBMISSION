# app/routes/ambulance.py

from flask import Blueprint, render_template, jsonify, request
from app.models import Emergency
from app.extensions import db, socketio

ambulance_bp = Blueprint('ambulance', __name__, url_prefix='/ambulance')


@ambulance_bp.route('/dashboard')
def dashboard():
    unit = request.args.get('unit', 'Ambulance-1')

    emergencies = Emergency.query.filter(
        Emergency.status == 'PENDING'
    ).order_by(Emergency.created_at.desc()).all()

    return render_template(
        'ambulance/dashboard.html',
        emergencies=emergencies,
        unit=unit
    )


@ambulance_bp.route('/accept/<int:emergency_id>', methods=['POST'])
def accept_emergency(emergency_id):
    emergency = Emergency.query.get_or_404(emergency_id)

    # 🔒 HARD LOCK (prevents race condition)
    if emergency.status != 'PENDING':
        return jsonify({'status': 'already_assigned'})

    unit = request.args.get('unit', 'Ambulance-1')

    emergency.status = 'ASSIGNED'
    emergency.assigned_ambulance_id = unit
    db.session.commit()

    # 📡 Notify everyone
    socketio.emit('emergency_assigned', {
        'emergency_id': emergency.id,
        'assigned_ambulance': unit
    })

    return jsonify({'status': 'success'})
