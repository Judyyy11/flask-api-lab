from flask import Flask
from flask_restful import Api, Resource, reqparse
from flask_sqlalchemy import SQLAlchemy

# Initialize Flask app
app = Flask(__name__)
api = Api(app)

# SQLite database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pets.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ------------------------
# Database Model
# ------------------------
class Pet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    species = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer, nullable=False)

# Create database
with app.app_context():
    db.create_all()

# ------------------------
# Request Parser
# ------------------------
pet_parser = reqparse.RequestParser()
pet_parser.add_argument("name", type=str, required=True, help="Name is required")
pet_parser.add_argument("species", type=str, required=True, help="Species is required")
pet_parser.add_argument("age", type=int, required=True, help="Age is required")

# ------------------------
# Resources
# ------------------------
class PetList(Resource):
    # GET all pets
    def get(self):
        pets = Pet.query.all()
        result = []
        for pet in pets:
            result.append({
                "id": pet.id,
                "name": pet.name,
                "species": pet.species,
                "age": pet.age
            })
        return result, 200

    # POST new pet
    def post(self):
        args = pet_parser.parse_args()
        new_pet = Pet(
            name=args["name"],
            species=args["species"],
            age=args["age"]
        )
        db.session.add(new_pet)
        db.session.commit()
        return {"message": "Pet added successfully"}, 201

class PetResource(Resource):
    # PUT update pet
    def put(self, pet_id):
        pet = Pet.query.get_or_404(pet_id)
        args = pet_parser.parse_args()
        pet.name = args["name"]
        pet.species = args["species"]
        pet.age = args["age"]
        db.session.commit()
        return {"message": "Pet updated successfully"}, 200

    # DELETE pet
    def delete(self, pet_id):
        pet = Pet.query.get_or_404(pet_id)
        db.session.delete(pet)
        db.session.commit()
        return {"message": "Pet deleted successfully"}, 200

# ------------------------
# API Routes
# ------------------------
api.add_resource(PetList, "/pets")
api.add_resource(PetResource, "/pets/<int:pet_id>")

# Run server
if __name__ == "__main__":
    app.run(debug=True)
    
# This is my Flask API project for Git lab activity


