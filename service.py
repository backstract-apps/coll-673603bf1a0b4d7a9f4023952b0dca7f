from sqlalchemy.orm import Session, aliased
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


async def get_assignments_id(db: Session, id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))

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
        "assignments_one": assignments_one,
    }
    return res


async def get_assets(db: Session):

    query = db.query(models.Assets)

    assets_all = query.all()
    assets_all = (
        [new_data.to_dict() for new_data in assets_all] if assets_all else assets_all
    )
    res = {
        "assets_all": assets_all,
    }
    return res


async def get_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    assets_one = query.first()

    assets_one = (
        (assets_one.to_dict() if hasattr(assets_one, "to_dict") else vars(assets_one))
        if assets_one
        else assets_one
    )

    res = {
        "assets_one": assets_one,
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )
    res = {
        "employees_all": employees_all,
    }
    return res


async def get_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "employees_one": employees_one,
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "employees_inserted_record": employees_inserted_record,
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
        "assignments_all": assignments_all,
    }
    return res


async def post_assets(db: Session, raw_data: schemas.PostAssets):
    serial_number: str = raw_data.serial_number
    type: str = raw_data.type
    condition: str = raw_data.condition

    record_to_be_added = {
        "type": type,
        "condition": condition,
        "serial_number": serial_number,
    }
    new_assets = models.Assets(**record_to_be_added)
    db.add(new_assets)
    db.commit()
    db.refresh(new_assets)
    assets_inserted_record = new_assets.to_dict()

    res = {
        "assets_inserted_record": assets_inserted_record,
    }
    return res


async def put_assets_id(db: Session, raw_data: schemas.PutAssetsId):
    id: int = raw_data.id
    serial_number: str = raw_data.serial_number
    type: str = raw_data.type
    condition: str = raw_data.condition

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))
    assets_edited_record = query.first()

    if assets_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "condition": condition,
            "serial_number": serial_number,
        }.items():
            setattr(assets_edited_record, key, value)

        db.commit()
        db.refresh(assets_edited_record)

        assets_edited_record = (
            assets_edited_record.to_dict()
            if hasattr(assets_edited_record, "to_dict")
            else vars(assets_edited_record)
        )
    res = {
        "assets_edited_record": assets_edited_record,
    }
    return res


async def delete_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assets_deleted = record_to_delete.to_dict()
    else:
        assets_deleted = record_to_delete
    res = {
        "assets_deleted": assets_deleted,
    }
    return res


async def put_employees_id(db: Session, raw_data: schemas.PutEmployeesId):
    id: int = raw_data.id
    name: str = raw_data.name

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {"id": id, "name": name}.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )
    res = {
        "employees_edited_record": employees_edited_record,
    }
    return res


async def delete_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete
    res = {
        "employees_deleted": employees_deleted,
    }
    return res


async def post_assignments(db: Session, raw_data: schemas.PostAssignments):
    asset_id: int = raw_data.asset_id
    employee_id: int = raw_data.employee_id
    assigned_date: str = raw_data.assigned_date
    returned_date: str = raw_data.returned_date

    record_to_be_added = {
        "asset_id": asset_id,
        "employee_id": employee_id,
        "assigned_date": assigned_date,
        "returned_date": returned_date,
    }
    new_assignments = models.Assignments(**record_to_be_added)
    db.add(new_assignments)
    db.commit()
    db.refresh(new_assignments)
    assignments_inserted_record = new_assignments.to_dict()

    res = {
        "assignments_inserted_record": assignments_inserted_record,
    }
    return res


async def put_assignments_id(db: Session, raw_data: schemas.PutAssignmentsId):
    id: int = raw_data.id
    asset_id: int = raw_data.asset_id
    employee_id: int = raw_data.employee_id
    assigned_date: str = raw_data.assigned_date
    returned_date: str = raw_data.returned_date

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))
    assignments_edited_record = query.first()

    if assignments_edited_record:
        for key, value in {
            "id": id,
            "asset_id": asset_id,
            "employee_id": employee_id,
            "assigned_date": assigned_date,
            "returned_date": returned_date,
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
        "assignments_edited_record": assignments_edited_record,
    }
    return res


async def delete_assignments_id(db: Session, id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assignments_deleted = record_to_delete.to_dict()
    else:
        assignments_deleted = record_to_delete
    res = {
        "assignments_deleted": assignments_deleted,
    }
    return res
