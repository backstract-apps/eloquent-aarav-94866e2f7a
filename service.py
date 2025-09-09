from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_tasks_task_id(db: Session, task_id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.task_id == task_id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    name: str = raw_data.name

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {"name": name, "user_id": user_id}.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_tasks_task_id(db: Session, raw_data: schemas.PutTasksTaskId):
    task_id: int = raw_data.task_id
    title: str = raw_data.title
    description: str = raw_data.description
    due_date: datetime.date = raw_data.due_date

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.task_id == task_id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "title": title,
            "task_id": task_id,
            "due_date": due_date,
            "description": description,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_task_id(db: Session, task_id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.task_id == task_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    title: str = raw_data.title
    description: str = raw_data.description
    due_date: datetime.date = raw_data.due_date

    record_to_be_added = {
        "title": title,
        "due_date": due_date,
        "description": description,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def post_assignments(db: Session, raw_data: schemas.PostAssignments):
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id

    record_to_be_added = {"task_id": task_id, "user_id": user_id}
    new_assignments = models.Assignments(**record_to_be_added)
    db.add(new_assignments)
    db.commit()
    db.refresh(new_assignments)
    assignments_inserted_record = new_assignments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_inserted_record": assignments_inserted_record},
    }
    return res


async def put_assignments_assignment_id(
    db: Session, raw_data: schemas.PutAssignmentsAssignmentId
):
    assignment_id: int = raw_data.assignment_id
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.assignment_id == assignment_id))
    assignments_edited_record = query.first()

    if assignments_edited_record:
        for key, value in {
            "task_id": task_id,
            "user_id": user_id,
            "assignment_id": assignment_id,
        }.items():
            setattr(assignments_edited_record, key, value)

        db.commit()
        db.refresh(assignments_edited_record)

        assignments_edited_record = (
            assignments_edited_record.to_dict()
            if hasattr(assignments_edited_record, "to_dict")
            else vars(assignments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_edited_record": assignments_edited_record},
    }
    return res


async def get_assignments(db: Session):

    query = db.query(models.Assignments)

    assignments_all = query.all()
    assignments_all = (
        [new_data.to_dict() for new_data in assignments_all]
        if assignments_all
        else assignments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_all": assignments_all},
    }
    return res


async def get_assignments_assignment_id(db: Session, assignment_id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.assignment_id == assignment_id))

    assignments_one = query.first()

    assignments_one = (
        (
            assignments_one.to_dict()
            if hasattr(assignments_one, "to_dict")
            else vars(assignments_one)
        )
        if assignments_one
        else assignments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_one": assignments_one},
    }
    return res


async def delete_assignments_assignment_id(db: Session, assignment_id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.assignment_id == assignment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assignments_deleted = record_to_delete.to_dict()
    else:
        assignments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_deleted": assignments_deleted},
    }
    return res
