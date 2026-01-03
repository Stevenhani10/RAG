from pydantic import BaseModel,Field, validator
from typing import Optional 
from bson.objectid import ObjectId

class Project (BaseModel):
    # MongoDB stores document IDs as ObjectId type.
    id: Optional[ObjectId]=Field(default=None, alias="_id")
    # ... means this field is required.
    project_id: str=Field(...,min_length=1) 

    @validator('project_id')
    def validate_project_id(cls,value):
        if not value.isalnum():
            raise ValueError('project_id must be an alpha numric') 

        return value


    class Config:
        arbitrary_types_allowed=True

# @classsmethod means method belongs to class not instance
# cls refers to class itself
# we can index mulitple fields by returning list containing the values of the fields
    @classmethod
    def get_indexes(cls):
        # this is the shape of indexes
        return[
            {
                "key":[
                    # 1 means ascending order
                    ("project_id",1)
                ],
                "name":"project_id_index_1", 
                "unique":True

            }
        ]