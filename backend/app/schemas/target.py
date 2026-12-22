from pydantic import BaseModel, ConfigDict

class TargetCreate(BaseModel):
    url : str
    target_type: str
    interval : int

class TargetOut(BaseModel):
    target_id : int
    url : str
    target_type: str
    interval : int
    owner_id : int
    
    model_config = ConfigDict(from_attributes=True)

class TargetUpdate(BaseModel):
    url : str
    target_type: str
    interval : int