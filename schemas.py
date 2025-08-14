from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Assets(BaseModel):
    serial_number: Optional[str]=None
    type: Optional[str]=None
    condition: Optional[str]=None


class ReadAssets(BaseModel):
    serial_number: Optional[str]=None
    type: Optional[str]=None
    condition: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Assignments(BaseModel):
    asset_id: Optional[int]=None
    employee_id: Optional[int]=None
    assigned_date: Optional[Any]=None
    returned_date: Optional[Any]=None


class ReadAssignments(BaseModel):
    asset_id: Optional[int]=None
    employee_id: Optional[int]=None
    assigned_date: Optional[Any]=None
    returned_date: Optional[Any]=None
    class Config:
        from_attributes = True




class PostEmployees(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssets(BaseModel):
    serial_number: Optional[str]=None
    type: Optional[str]=None
    condition: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: Optional[int]=None
    serial_number: Optional[str]=None
    type: Optional[str]=None
    condition: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssignments(BaseModel):
    asset_id: Optional[int]=None
    employee_id: Optional[int]=None
    assigned_date: Optional[str]=None
    returned_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssignmentsId(BaseModel):
    id: Optional[int]=None
    asset_id: Optional[int]=None
    employee_id: Optional[int]=None
    assigned_date: Optional[str]=None
    returned_date: Optional[str]=None

    class Config:
        from_attributes = True

