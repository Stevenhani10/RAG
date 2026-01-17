from pydantic import BaseModel,Field, validator
from typing import Optional 
from bson.objectid import ObjectId

class DataChunk (BaseModel):

    # MongoDB stores document IDs as ObjectId type.
    # none means that the field is optional
    # alias to be not ignored by pydantic
    id: Optional[ObjectId]=Field(default=None, alias="_id")
    # ... means field is required
    chunk_text: str= Field(...,min_length=1)
    chunk_metadata: dict
    chunk_order: int=Field(...,gt=0)
    chunk_project_id: ObjectId
    chunk_asset_id:ObjectId
    # indexing field for faster search




    class Config:
        arbitrary_types_allowed=True


    @classmethod
    def get_indexes(cls):
        # this is the shape of indexes
        # unique false because multiple chunks can belong to same project
        return[
            {
                "key":[
                    # 1 means ascending order
                    ("chunk_project_id",1)
                ],
                "name":"chunk_project_id_index_1", 
                "unique":False

            }
        ]