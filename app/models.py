#defining a model - basically a python class which represents tables in our database

from app import db

class Task(db.Model):
    task_id = db.Column(db.Integer, primary_key = True)
    task_title = db.Column(db.String(100), nullable = False)
    task_status = db.Column(db.String(20), default="Pending")