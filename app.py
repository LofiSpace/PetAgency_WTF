from flask import Flask, render_template, flash, redirect
from flask_debugtoolbar import DebugToolbarExtension
from models import db, connect_db, Pet
from forms import AddPetForm, EditPetForm

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql:///petagency_db'
app.config['SQLALCHEMY_ECHO'] = True
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = "abc123"
app.config['DEBUG_TB_INTERCEPT_REDIRECTS'] = False

debug = DebugToolbarExtension(app)

connect_db(app)

@app.route('/')
def show_homepage():
    """Show homepage with available and unavailable pets."""
    available_pets = Pet.query.filter_by(available=True).all()
    unavailable_pets = Pet.query.filter_by(available=False).all()
    return render_template(
        'home.html',
        available_pets=available_pets,
        unavailable_pets=unavailable_pets
    )

@app.route('/add', methods=["GET", "POST"])
def show_add_form():
    """
    Show the add pet form and handle submission.
    Creates a new Pet and adds to the database.
    """
    form = AddPetForm()

    if form.validate_on_submit():
        # Create new pet using form data
        new_pet = Pet(
            name=form.name.data,
            species=form.species.data,
            age=form.age.data,
            photo_url=form.photo_url.data or None,
            notes=form.notes.data or None
        )

        db.session.add(new_pet)
        db.session.commit()

        flash(f"{new_pet.name} the {new_pet.species}, age {new_pet.age}, has been added!")
        return redirect("/")
    
    return render_template('add_pet_form.html', form=form)

@app.route('/<int:pet_id>', methods=["GET", "POST"])
def show_pet_details(pet_id):
    """
    Show pet details with an edit form, handle updates.
    """
    pet = Pet.query.get_or_404(pet_id)
    form = EditPetForm(obj=pet)

    if form.validate_on_submit():
        # Update pet attributes
        pet.photo_url = form.photo_url.data or None
        pet.notes = form.notes.data or None
        pet.available = form.available.data
        db.session.commit()
        
        flash(f"{pet.name}'s details have been updated.")
        return redirect(f'/{pet.id}')

    return render_template('pet_details.html', pet=pet, form=form)