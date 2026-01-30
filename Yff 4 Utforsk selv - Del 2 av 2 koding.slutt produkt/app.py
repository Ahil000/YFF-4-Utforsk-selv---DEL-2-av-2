from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)


def load_tasks():
    try:
        with open('todos.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open('todos.json', 'w') as f:
        json.dump(tasks, f)

@app.route('/')
def index():
    tasks = load_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add_task', methods=['POST'])
def add_task():
    task = request.form['task']
    tasks = load_tasks()
    tasks.append({'task': task, 'completed': False})
    save_tasks(tasks)
    return jsonify({'status': 'success'})

@app.route('/delete_task', methods=['POST'])
def delete_task():
    task_id = int(request.form['task_id'])
    tasks = load_tasks()
    tasks.pop(task_id)
    save_tasks(tasks)
    return jsonify({'status': 'success'})

@app.route('/mark_complete', methods=['POST'])
def mark_complete():
    task_id = int(request.form['task_id'])
    tasks = load_tasks()
    tasks[task_id]['completed'] = not tasks[task_id]['completed']
    save_tasks(tasks)
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True)
