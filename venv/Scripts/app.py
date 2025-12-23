from flask import Flask, request,jsonify
#initialize app
app = Flask(__name__)
#dictionary to save the data
students=[
    {"id":1, "name":"kathy", "age":30, "profession":"teacher", "nationality":"kenyan"},
    {"id":2, "name":"Ray", "age":50, "profession":"farmer", "nationality":"Ugandan"}
    ]
@app.route('/', methods=['POST'])
def send_all():
    #receive the request as json
    data= request.get_json()

    #validate the data to send
    required_fields=["name", "age", "profession", "nationality" ]
    for field in required_fields:
        if field not in data:
            print(field, "is missing")

    #a new record of data received- dictionary
    student={
        "id":data["id"],
         "name":data["name"],
         "age":data["age"],
         "profession":data["profession"],
          "nationality":data["nationality"]
        } 
       
    
    students.append(student)
    return jsonify("a new record added successfully")

#get all endpoint
@app.route('/all', methods=['GET']) 
def get_all():

    if not students:
        return jsonify({"message": "the record does not exist"})
    return students 

#get by id
@app.route('/<int:user_id>', methods=['GET'])
def get_by_id(user_id):
    for student in students:
        if user_id==student["id"]:
            return student
    return jsonify({"message": "the student does not exist"})


#update endpoint
@app.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    #server receives data in json format
    data=request.get_json()
    #check if user exists using the id
    for student in students:
        if user_id==student['id']:
            student["name"] = data.get("name", student["name"])
            student["age"] = data.get("age", student["age"])
            student["profession"] = data.get("profession", student["profession"])
            student["nationality"] = data.get("nationality", student["nationality"])
            return jsonify({"message": "user updated successfully"})      
    return jsonify({"error":"the user does not exist"})
   

#delete endpoint 
@app.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    # Loop through the list
    for student in students:
        if user_id == student["id"]:
            students.remove(student)
            return jsonify({"message": "user deleted successfully"})
    
    # If not found
    return jsonify({"error": "the user does not exist"})                        



    










if __name__ == '__main__':
    app.run(debug=True)
    