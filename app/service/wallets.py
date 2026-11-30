from decimal import Decimal
from fastapi import HTTPException
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool
from app.api.v1 import wallets
from app.enum import CurrencyEnum
from app.schemas import CreateWalletRequest, TotalBalance, WalletResponse
from app.repository import wallets as wallets_repository
from app.service.models import User
from app.service import exchange_service 



async def get_balance(db: Session, current_user: User) -> TotalBalance:
    wallets = await run_in_threadpool(wallets_repository.get_all_wallets,db, current_user.id)
    
    total_balance = Decimal("0.0000")
    
    for wallet in wallets:
        if wallet.currency == CurrencyEnum.UZS:
            total_balance += wallet.balance
        else:
            exchange_rate = await exchange_service.get_exchange_rate(wallet.currency, CurrencyEnum.UZS)
            total_balance += exchange_rate * wallet.balance
            
    return TotalBalance(total_balance=total_balance)
def create_wallet(db: Session , current_user: User, wallet: CreateWalletRequest) -> WalletResponse:
    
     
    
      wallet = wallets_repository.create_wallet(db,current_user.id,wallet.name, wallet.initial_balance, wallet.currency)
      db.commit()
    
      return WalletResponse.model_validate(wallet)
   
def get_all_wallets(db: Session, current_user: User):
    wallets = wallets_repository.get_all_wallets(db, current_user.id) 
    return [WalletResponse.model_validate(wallet) for wallet in wallets]
