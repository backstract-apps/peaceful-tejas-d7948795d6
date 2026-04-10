from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AnalysisJobs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    input_type: Optional[str]=None
    input_value: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAnalysisJobs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    input_type: Optional[str]=None
    input_value: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BusinessProfiles(BaseModel):
    job_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    pillars: Optional[str]=None
    target_audience: Optional[str]=None


class ReadBusinessProfiles(BaseModel):
    job_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    pillars: Optional[str]=None
    target_audience: Optional[str]=None
    class Config:
        from_attributes = True


class KeywordNodes(BaseModel):
    job_id: Optional[Union[int, float]]=None
    keyword_text: Optional[str]=None
    branch_type: Optional[str]=None
    intent: Optional[str]=None


class ReadKeywordNodes(BaseModel):
    job_id: Optional[Union[int, float]]=None
    keyword_text: Optional[str]=None
    branch_type: Optional[str]=None
    intent: Optional[str]=None
    class Config:
        from_attributes = True




class PostAnalysisJobs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    input_type: Optional[str]=None
    input_value: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnalysisJobsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    input_type: Optional[str]=None
    input_value: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostKeywordNodes(BaseModel):
    job_id: Optional[Union[int, float]]=None
    keyword_text: Optional[str]=None
    branch_type: Optional[str]=None
    intent: Optional[str]=None

    class Config:
        from_attributes = True



class PutKeywordNodesId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    keyword_text: Optional[str]=None
    branch_type: Optional[str]=None
    intent: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostBusinessProfiles(BaseModel):
    job_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    pillars: Optional[str]=None
    target_audience: Optional[str]=None

    class Config:
        from_attributes = True



class PutBusinessProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    pillars: Optional[str]=None
    target_audience: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAnalysisJobsIdQueryParams(BaseModel):
    """Query parameter validation for get_analysis_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetKeywordNodesIdQueryParams(BaseModel):
    """Query parameter validation for get_keyword_nodes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalysisJobsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analysis_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteKeywordNodesIdQueryParams(BaseModel):
    """Query parameter validation for delete_keyword_nodes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBusinessProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_business_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBusinessProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_business_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
