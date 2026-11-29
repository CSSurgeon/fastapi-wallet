from datetime import datetime

from fastapi import APIRouter, HTTPException,Query
from fastapi.params import Depends
from sqlalchemy.orm import Session

from app.schemas import OperationRequest, OperationResponse, TransferCreateSchema
from app.service import operations as operations_service
from app.service.dependency import get_current_user, get_db
from app.service.models import User

router = APIRouter()


@router.post("/operation/income", response_model=OperationResponse)
def add_income(operation: OperationRequest, db: Session = Depends(get_db),  current_user: User = Depends(get_current_user)):
    return operations_service.add_income(db,current_user,operation)


@router.post("/operation/expense", response_model=OperationResponse)
def add_expense(operation: OperationRequest, db: Session = Depends(get_db),  current_user: User = Depends(get_current_user)):
    
    return operations_service.add_expense(db,current_user,operation)


@router.get("/operations", response_model=list[OperationResponse])
def get_operations_list(
    wallet_id: int | None = Query(None),
    date_from: datetime | None = Query(None),
    date_to: datetime | None = Query(None),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[OperationResponse]:
    return operations_service.get_operations_list(db, user, wallet_id, date_from, date_to)

@router.post(path="/operations/transfer", response_model=OperationResponse)
async def create_transfer(
    payload: TransferCreateSchema,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return await operations_service.create_transfer(
        db,
        user_id=user.id,
       from_wallet_id=payload.from_wallet_id,
       to_wallet_id=payload.to_wallet_id,
       amount=payload.amount,

    )
 