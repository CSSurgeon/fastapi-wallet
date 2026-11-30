from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session 
from app.service.dependency import get_db, get_current_user
from  app.service import wallets as wallet_service
from app.schemas import CreateWalletRequest, TotalBalance, WalletResponse
from app.service.models import User


router = APIRouter()

@router.get("/balance", response_model=TotalBalance)
async def get_balance(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await wallet_service.get_balance(db, current_user,)


@router.post("/wallets", response_model=WalletResponse, status_code=201)
def create_wallet(wallet: CreateWalletRequest, db: Session = Depends(get_db),  current_user: User = Depends(get_current_user)):
   return wallet_service.create_wallet(db,current_user ,wallet)

@router.get("/wallets", response_model=list[WalletResponse])
def get_all_wallets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return wallet_service.get_all_wallets(db, current_user)

