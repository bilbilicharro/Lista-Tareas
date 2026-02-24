from todor import database

class User(database.Model):
    id = database.Column(database.Integer, primary_key = True)
    username = database.Column(database.String(20), unique = True, nullable = False)
    password = database.Column(database.Text, nullable = False)
    def __init__(self, username, password):
        self.username = username
        self.password = password
    def __repr__(self):
        return f"<user: {self.username}>"
    
class Tarea(database.Model):
    id = database.Column(database.Integer, primary_key = True)
    created_by = database.Column(database.Integer, database.ForeignKey('user.id'))
    title = database.Column(database.String(100), nullable = False)
    description = database.Column(database.Text)
    state = database.Column(database.Boolean, default=False)
    due_date = database.Column(database.Date, nullable=True)
    category = database.Column(database.String(50), nullable=True)
    
    def __init__(self, created_by, title, description, due_date=None, category=None):
        self.created_by = created_by
        self.title = title
        self.description = description
        self.state=False
        self.due_date = due_date
        self.category = category
        
    def __repr__(self):
        return f"<title: {self.title}>"
    
