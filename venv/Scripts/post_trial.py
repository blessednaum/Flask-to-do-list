from flask import Flask, request,jsonify

#initialize app
app = Flask(__name__)

students=[
    {
        "firstname":" Mary",
        "lastname": "Mathai",
        "age": 30,
    }
]

#post request
@app.route('/', methods= ['POST'])
def add_student():
#turn request to json
    data = request.get_json()
    student ={
    "id" : data.get('id'),
    "title" : data.get('title'),
    "description" : data.get('description'),
    "status" : data.get( 'status'),
    "created_at" : data.get('created_at'),
    "due_date" : data.get('due_date'), 
    }

    students.append(student)
      
    return jsonify(students)
    














if __name__ == '__main__':
    app.run(debug=True)