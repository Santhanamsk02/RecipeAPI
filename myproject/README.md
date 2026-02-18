This is an Recipe API That Will Load all The Data From The JSON File
ANd Then Store The Data In The MYSQL DB
The Command To Load The Data In The DB: *python load_data.py*

This Program Will Omit all The Json Data Which Are Having null values

The DB Model Schema is , 

![DB MODEL SCHEMA](image.png)



Two Api Edpoints Have Been Created

1. /api/recipes/?page=4&limit=30

This Will Fetch All The recipes With Pagination Functionality Also
For Each page By Default 10 recipes will be displayed
We can change The Limit as well as PageNo

2. /api/recipes/search/?title=pie&cuisine=Southern&rating=<=4.5&calories=<=180

This Will Fetch All The Recipes Based On The Search Query On The API

rating -> (<,>,<=,>=,=) (conditional Filteration)

calories -> (<,>,<=,>=,=) (conditional Filteration)

title (parital match)

cuisine

total_time -> (<,>,<=,>=,=) (conditional Filteration)


Steps To Run The Server

Step 1: pip install pip install django djangorestframework (To Install The Required Libraries)

step 2: django-admin startproject myproject (To Create An Project)

step 3: python manage.py startapp myapp (To Create An App)

step 4: python manage.py makemigrations(To Create An Migrate File)

step 5: python manage.py migrate(To Run The SQL command On DB)

step 6: python load_data.py (To Load All The Data From The JSON File Into The DB)

step 7: python manage.py runserver (To Run The Server)

now the Server Will Be Availabe at http://127.0.0.1:8000/api/







