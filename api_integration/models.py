from pydantic import BaseModel, ConfigDict, Field

class Address(BaseModel):
    model_config = ConfigDict(extra="ignore")
    city:str
    street:str

class Company(BaseModel):
    name:str

class SourceUser(BaseModel):
    id:int
    name:str
    username:str
    email:str
    address:Address
    company:Company

class TargetUser(BaseModel):
    user_id:int = Field(alias="userId")
    title:str
    body:str