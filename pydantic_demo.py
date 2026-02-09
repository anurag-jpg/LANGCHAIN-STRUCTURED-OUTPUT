from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student(BaseModel):
    
    name:str
    age:Optional[int]=None
    email:EmailStr
    cgpa:float=Field(gt=0,lt=10,default=5,description='A decimal value representing the cgpa of the student')

new_student={'name':'nitish','age':32,'email':'abc@gmil.com'}

student=Student(**new_student)

print(student.model_dump(include={'age'}))  
print(student.model_dump_json())