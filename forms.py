from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, BooleanField
from wtforms.validators import InputRequired, Optional, URL, NumberRange, AnyOf

class AddPetForm(FlaskForm):
    """Form for adding a new pet to the adoption agency."""

    name = StringField(
        "Pet Name",
        validators=[InputRequired(message="Pet name is required.")]
    )
    species = StringField(
        "Species",
        validators=[
            InputRequired(message="Species is required."),
            AnyOf(
                ["cat", "dog", "porcupine"],
                message="Species must be either cat, dog, or porcupine."
            )
        ]
    )
    age = FloatField(
        "Age",
        validators=[
            InputRequired(message="Age is required."),
            NumberRange(min=0, max=30, message="Age must be between 0 and 30.")
        ]
    )
    photo_url = StringField(
        "Photo URL",
        validators=[Optional(), URL(require_tld=True, message="Enter a valid URL.")]
    )
    notes = StringField(
        "Notes",
        validators=[Optional()]
    )

class EditPetForm(FlaskForm):
    """Form for editing existing pet details."""

    photo_url = StringField(
        "Photo URL",
        validators=[Optional(), URL(require_tld=True, message="Enter a valid URL.")]
    )
    notes = StringField(
        "Notes",
        validators=[Optional()]
    )
    available = BooleanField(
        "Available",
        validators=[Optional()] 
    )