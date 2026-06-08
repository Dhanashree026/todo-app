from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/')
def view_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    tasks = Task.query.all()
    return render_template('tasks.html', tasks=tasks)

@tasks_bp.route('/add', methods=["POST"])
def add_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))

    task_title = request.form.get('task_title')
    if task_title:
        new_task = Task(task_title=task_title, task_status = "Pending")
        db.session.add(new_task)
        db.session.commit()
        flash('Task added successfully', 'success')

    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/toggle/<int:task_id>', methods= ["POST"])
def toggle_status(task_id):
    task = db.session.get(Task, task_id)
    if task:
        if task.task_status == 'Pending':
            task.task_status = 'Working'
        elif task.task_status == 'Working':
            task.task_status = 'Done'
        else:
            task.task_status = 'Pending'
        db.session.commit()

    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/clear', methods=["POST"])
def clear_tasks():
    Task.query.delete()
    db.session.commit()
    flash('All tasks cleared!', 'info')
    return redirect(url_for('tasks.view_tasks'))




