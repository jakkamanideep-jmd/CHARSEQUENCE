from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField
from wtforms.validators import data_required,email,Length,EqualTo



class entryform(FlaskForm):
    username=StringField("username",validators=[data_required()])
    email=StringField("email",validators=[])
    submit=SubmitField("ENTER")


class gameform(FlaskForm):
    guess=StringField(validators=[data_required()])    
    submit=SubmitField("submit")