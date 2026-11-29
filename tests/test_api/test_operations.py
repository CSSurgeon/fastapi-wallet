from decimal import Decimal

from sqlalchemy.orm import Session
from starlette.testclient import TestClient
from app.service.models import User, Wallet
from app.enum import CurrencyEnum


def test_add_expense_success(client: TestClient, db_session: Session):
    user = User(login="test")
    db_session.add(user)
    db_session.flush()
    wallet = Wallet(name="card", balance=200, user_id=user.id,currency=CurrencyEnum.SUM)
    db_session.add(wallet)
    db_session.commit()
    db_session.refresh(wallet)

    response = client.post("/api/v1/operation/expense",
                            json ={
                                
                                "wallet_name": "card",
                                "amount": 50.0,
                                "description": "Food"
                            },
                            headers={"Authorization": f"Bearer {user.login}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["type"] == "expense"
    assert data["wallet_id"] == wallet.id
    assert Decimal(str(data["amount"])) == Decimal(50)
    assert data["category"] == "Food"

    db_session.refresh(wallet)
    assert wallet.balance == Decimal(150)


    
def test_add_expense_negative_amount(client: TestClient, db_session: Session):
    user = User(login="test")
    db_session.add(user)
    db_session.flush()
    wallet = Wallet(name="card", balance=200, user_id=user.id, currency=CurrencyEnum.SUM)
    db_session.add(wallet)
    db_session.commit()

    response = client.post(
        "/api/v1/operation/expense",
        json={"wallet_name": "card", "amount": -50.0, "description": "Food"},
        headers={"Authorization": f"Bearer {user.login}"},
    )

    assert response.status_code == 422
    db_session.refresh(wallet)
    assert wallet.balance == Decimal(200)
    
