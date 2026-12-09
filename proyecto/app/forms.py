from flask_wtf import FlaskForm # importamos los formularios de flask
from wtforms import StringField, SubmitField, PasswordField, BooleanField # estos son los tipos de campo de formulario que vamos a utilizar
from wtforms.validators import DataRequired, Length # estos son requisitos que vamos a pedir en algunos de los campos


# creamos el formulario
class LoginForm(FlaskForm): # nuestra clase con el formulario de login dentro
    # aquí las variables que vamos a utilizar en el formulario
    username = StringField('Usuario', validators=[DataRequired(), Length(min=2, max=20)]) # declaramos el campo de texto que recoge el usuario
    password = PasswordField('Contraseña', validators=[DataRequired()])
    remember_me = BooleanField('Recuérdame')
    submit = SubmitField('Login')
