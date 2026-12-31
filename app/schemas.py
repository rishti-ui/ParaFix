from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

class UserCreate(BaseModel):
    full_name : str =Field(min_length=2 , max_length=100)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=20)
    password: str = Field(min_length=8)

class UserResponse(BaseModel):
    user_id : int
    full_name : str
    email : EmailStr
    phone : str | None
    role : str
    account_status : str 
    created_at : datetime
    model_config = ConfigDict(from_attributes=True)
    
class UserUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=100)
    phone: str | None = Field(default=None, max_length=20)

class UserLogin(BaseModel):
    email : EmailStr
    password : str

class Token(BaseModel):
    access_token : str
    token_type : str    


class AreaCreate(BaseModel):
    area_name : str = Field(min_length=2, max_length=100)
    city: str = Field(min_length=2, max_length=100)
    district: str = Field(min_length=2, max_length=100)

class AreaResponse(BaseModel):
    area_id : int 
    area_name : str 
    city: str 
    district : str 
    created_at : datetime
    model_config = ConfigDict(from_attributes=True)        

class CategoryCreate(BaseModel):
    category_name : str = Field(min_length=2,max_length=100)
    description : str | None = None
    
class CategoryResponse(BaseModel):
    category_id : int
    category_name : str 
    description : str | None
    is_active : bool
    created_at : datetime
    model_config = ConfigDict(from_attributes=True)

class ComplaintCreate(BaseModel):
    category_id : int
    area_id : int 
    title: str = Field(min_length=5,max_length=200)
    description: str = Field(min_length=10)
    location_details: str = Field(min_length=3 , max_length=255)

class ComplaintResponse(BaseModel):
    complaint_id : int 
    user_id : int 
    category_id : int 
    area_id : int 
    title : str
    description: str 
    location_details : str
    status : str
    priority : str
    rejection_reason : str | None = None
    created_at : datetime
    updated_at : datetime
    model_config = ConfigDict(from_attributes=True)  

class ComplaintUpdate(BaseModel):
    title : str | None = Field(default=None , min_length=5 , max_length=200)
    description : str | None = Field(default=None,min_length=10)
    location_details : str | None = Field(default=None,min_length=3,max_length=255) 

class ComplaintHistoryCreate(BaseModel):
    complaint_id: int
    field_changed: str
    old_value: str | None = None
    new_value: str | None = None
    note: str | None = None


class ComplaintHistoryResponse(BaseModel):
    history_id: int
    complaint_id: int
    changed_by: int
    field_changed: str
    old_value: str | None
    new_value: str | None
    note: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class ComplaintMediaResponse(BaseModel):
    media_id: int
    complaint_id: int
    file_path: str
    uploaded_at: datetime

    model_config = ConfigDict(from_attributes=True)

class VoteCreate(BaseModel):
    complaint_id: int


class VoteResponse(BaseModel):
    vote_id: int
    user_id: int
    complaint_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class ModeratorAreaCreate(BaseModel):
    moderator_id: int
    area_id: int


class ModeratorAreaResponse(BaseModel):
    assignment_id: int
    moderator_id: int
    area_id: int
    assigned_at: datetime

    model_config = ConfigDict(from_attributes=True)

            
