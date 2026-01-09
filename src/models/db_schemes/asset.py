from pydantic import BaseModel,Field, validator
from typing import Optional 
from bson.objectid import ObjectId
from datetime import datetime, timezone


class Asset (BaseModel):

    # MongoDB stores document IDs as ObjectId type.
    id: Optional[ObjectId]=Field(default=None, alias="_id")
    asset_project_id: ObjectId
    asset_type: str= Field(...,min_length=1)
    # asset name is the file_id in the upload service 
    asset_name:str= Field(...,min_length=1)
    asset_size:int=Field(ge=0,default=0)
    # asset config is additional data with the asset and it is optional
    asset_config: dict=Field(default=None)
    # the date of putting this asset into the database
    asset_pushed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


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
                    ("asset_project_id",1)
                ],
                "name":"asset_project_id_index_1", 
                "unique":False

            },
            {
                "key":[
                    # 1 means ascending order
                    ("asset_project_id",1),
                    ("asset_name",1)
                ],
                # unique because there will be only one asset with the same name and id in a project
                "name":"asset_project_id_name_index_1", 
                "unique":True

            }
        ]
    