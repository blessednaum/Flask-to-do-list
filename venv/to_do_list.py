from flask import Flask, request,jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
#initialize the app
app=Flask(__name__)

#connect to flask app
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+mysqlconnector://root@localhost:3306/to_do_list"
#connect flask app to database 
db=SQLAlchemy(app)
#create the tables
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), ) 
    priority = db.Column(db.String(10), ) 
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    due_date = db.Column(db.DateTime, nullable=True)
#Convert object → dictionary
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "created_at": self.created_at.strftime("%Y-%m-%d") if self.created_at else None,
            "due_date": self.due_date.strftime("%Y-%m-%d") if self.due_date else None,
        }



with app.app_context():
    db.create_all()

#post endpoint
@app.route('/', methods=['POST'])
def add_new():
#receive the request and convert it to json
    data=request.get_json()
#validate the data
    if not data.get('title') or not data.get('description'):
        return({"message": "value is missing"})
    #the data you are sending
    my_task= Task(
       
        title= data.get('title'),
           description= data.get('description'),
          status= data.get('status'),
           priority= data.get('priority'),
            created_at= data.get('created_at'),
            due_date= data.get('due_date')
                            )
    
   
    #use sessions to save into the table
    db.session.add(my_task)
    db.session.commit()

    return jsonify({"message": "task added successfully"})

#get all endpoint
@app.route('/all', methods=['GET'])
def get_all():
    #create a variabe to store the fetched data
   tasks=Task.query.all()
   return (tasks.to_dict())
   #convert result into a dictionary
   all_task=[] 
   for task in tasks:
       all_task.append(task.to_dict())

   #response
   return jsonify(all_task)
#get by id endpoint
@app.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    #get the id from db
    task =Task.query.get(id)
    if not task:
        return jsonify({"error":"the id does not exist"})
    #get the fields of that id
    return jsonify({
        "id":task.id,
        "title":task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "created_at": task.created_at,
        "created_at": task.created_at,
        "due_date": task.due_date

    })

#update endpoint
@app.route('/<int:id>', methods=['PUT'])
def update_task(id):
    #convert to json
    data=request.get_json()
    #query the id from database
    task=Task.query.get(id)
    #check if id exists
    if not task:
        return({"error": "the id does not exist"})
    
    task.title= data.get('title', task.title)
    task.description= data.get('description', task.description)
    task.status= data.get('  status', task.status)
    task.priority= data.get('priority', task.priority)
    task.due_date= data.get('due_date', task.due_date)

    db.session.commit()

    return jsonify({"message": "task updated successfully"})

#delete endpoint
@app.route('/<int:id>', methods=['DELETE'])
def delete_task(id):
    #get id from db
    my_task = Task.query.get(id)
    #check if id exists
    if not my_task:
        return jsonify({"error": "the id does not exist"})
    #delete 
    db.session.delete(my_task)
    db.session.commit()

    return jsonify({ "message": "Task deleted successfully"})

   
    
    











if __name__ =='__main__':
    app.run(debug=True)