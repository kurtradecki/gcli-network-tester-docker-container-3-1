from flask import Flask, render_template, request, jsonify
import subprocess
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/execute', methods=['POST'])
def execute():
    data = request.json
    command = data.get('command')
    
    if not command:
        return jsonify({'output': 'Error: No command provided'}), 400
    
    try:
        # Run command in a shell environment
        # Using a timeout to prevent hanging processes
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
        output = result.stdout + result.stderr
        if not output:
            output = "(No output)"
        return jsonify({'output': output})
    except subprocess.TimeoutExpired:
        return jsonify({'output': 'Error: Command timed out after 30 seconds'}), 504
    except Exception as e:
        return jsonify({'output': f'Error: {str(e)}'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
