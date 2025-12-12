from flask import Flask, render_template_string, send_from_directory
from flask_socketio import SocketIO, emit
import numpy as np
import json
import time
import threading
import os

from util.engine import Engine
from util.object import Obj

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

engine = None
simulation_running = False
simulation_thread = None
speedup = 1
focus_on_object = 0  

def simulation_loop():
    global simulation_running, engine, speedup, focus_on_object
    
    while simulation_running:
        if engine is not None:
            for _ in range(10 * speedup):
                engine.runSimulationStep()
            objects_data = []
            for obj in engine.objects:
                obj_dict = {
                    'id': obj.identifier,
                    'position': obj.position.tolist(),
                    'radius': obj.radius,
                    'color': obj.color,
                    'mass': obj.mass if hasattr(obj, 'mass') else 0
                }
                if hasattr(obj, 'name') and obj.name is not None:
                    obj_dict['name'] = obj.name
                
                objects_data.append(obj_dict)
            socketio.emit('simulation_update', {
                'objects': objects_data,
                'focus_on_object': focus_on_object,
                'time': time.time()
            })
        
        time.sleep(1/30)

@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('connected', {'data': 'Connected to simulation server'})

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

@socketio.on('start_simulation')
def handle_start(data):
    global simulation_running, simulation_thread, engine, speedup
    
    if not simulation_running:
        if 'engine' in data:
            pass
        
        if 'speedup' in data:
            speedup = data['speedup']
        
        simulation_running = True
        simulation_thread = threading.Thread(target=simulation_loop)
        simulation_thread.daemon = True
        simulation_thread.start()
        emit('simulation_started', {'status': 'running'})

@socketio.on('stop_simulation')
def handle_stop():
    global simulation_running
    simulation_running = False
    emit('simulation_stopped', {'status': 'stopped'})

@socketio.on('set_speedup')
def handle_speedup(data):
    global speedup
    speedup = data.get('speedup', 1)
    emit('speedup_updated', {'speedup': speedup})

@socketio.on('set_focus')
def handle_focus(data):
    global focus_on_object
    focus_on_object = data.get('object_id', 0)
    emit('focus_updated', {'focus_on_object': focus_on_object})

@socketio.on('get_state')
def handle_get_state():
    global engine, focus_on_object
    if engine is not None:
        objects_data = []
        for obj in engine.objects:
            obj_dict = {
                'id': obj.identifier,
                'position': obj.position.tolist(),
                'radius': obj.radius,
                'color': obj.color,
                'mass': obj.mass if hasattr(obj, 'mass') else 0
            }
            
            if hasattr(obj, 'name') and obj.name is not None:
                obj_dict['name'] = obj.name
            
            objects_data.append(obj_dict)
        
        emit('state_update', {
            'objects': objects_data,
            'focus_on_object': focus_on_object
        })

def set_engine(eng):
    global engine
    engine = eng

@app.route('/')
def index():
    return send_from_directory(os.path.dirname(__file__), 'index.html')

@app.route('/styles.css')
def css():
    return send_from_directory(os.path.dirname(__file__), 'styles.css')

def run_server(eng, host='0.0.0.0', port=5000, debug=False):
    set_engine(eng)
    print(f"\nStarting web visualizer at http://localhost:{port}")
    socketio.run(app, host=host, port=port, debug=debug, allow_unsafe_werkzeug=True)

