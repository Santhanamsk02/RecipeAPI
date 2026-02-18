import os
import django
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()


from myapp.models import Recipe
try:
    with open('data.json','r') as file:
        data=json.load(file)
        for key,value in data.items():
            flag=True
            for k,v in value.items():
                if(value[k] is None):
                    flag=False
            if(flag):
                Recipe.objects.create(
                        cuisine=value["cuisine"],
                        title=value["title"],
                        rating=value["rating"],
                        prep_time=value["prep_time"],
                        cook_time=value["cook_time"],
                        total_time=value["total_time"],
                        description=value["description"],
                        nutrients=value["nutrients"],
                        serves=value["serves"]
                    )


except Exception as E:
    print(E)