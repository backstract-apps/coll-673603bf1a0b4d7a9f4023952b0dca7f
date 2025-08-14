from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/assignments/id')
async def get_assignments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_assignments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/assets/')
async def get_assets(db: Session = Depends(get_db)):
    try:
        return await service.get_assets(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/assets/id')
async def get_assets_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_assets_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/')
async def get_employees(db: Session = Depends(get_db)):
    try:
        return await service.get_employees(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/id')
async def get_employees_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_employees_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/employees/')
async def post_employees(raw_data: schemas.PostEmployees, db: Session = Depends(get_db)):
    try:
        return await service.post_employees(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/assignments/')
async def get_assignments(db: Session = Depends(get_db)):
    try:
        return await service.get_assignments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/assets/')
async def post_assets(raw_data: schemas.PostAssets, db: Session = Depends(get_db)):
    try:
        return await service.post_assets(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/assets/id/')
async def put_assets_id(raw_data: schemas.PutAssetsId, db: Session = Depends(get_db)):
    try:
        return await service.put_assets_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/assets/id')
async def delete_assets_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_assets_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/employees/id/')
async def put_employees_id(raw_data: schemas.PutEmployeesId, db: Session = Depends(get_db)):
    try:
        return await service.put_employees_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/employees/id')
async def delete_employees_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_employees_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/assignments/')
async def post_assignments(raw_data: schemas.PostAssignments, db: Session = Depends(get_db)):
    try:
        return await service.post_assignments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/assignments/id/')
async def put_assignments_id(raw_data: schemas.PutAssignmentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_assignments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/assignments/id')
async def delete_assignments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_assignments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

