from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.date]=None


class ReadTasks(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Assignments(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None


class ReadAssignments(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksTaskId(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAssignments(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutAssignmentsAssignmentId(BaseModel):
    assignment_id: Optional[int]=None
    user_id: Optional[int]=None
    task_id: Optional[int]=None

    class Config:
        from_attributes = True

