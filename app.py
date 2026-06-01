from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    completed_count = sum(task['completed'] for task in tasks)
    return render_template(
        'index.html',
        tasks=tasks,
        total_tasks=len(tasks),
        completed_tasks=completed_count
    )

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form.get('task')

    if task:
        tasks.append({
            'title': task,
            'completed': False
        })

    return redirect('/')

@app.route('/delete/<int:id>')
def delete_task(id):
    if 0 <= id < len(tasks):
        tasks.pop(id)

    return redirect('/')

@app.route('/complete/<int:id>')
def complete_task(id):
    if 0 <= id < len(tasks):
        tasks[id]['completed'] = not tasks[id]['completed']

    return redirect('/')

@app.route('/edit/<int:id>', methods=['POST'])
def edit_task(id):
    new_title = request.form.get('new_task')

    if 0 <= id < len(tasks) and new_title:
        tasks[id]['title'] = new_title

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)