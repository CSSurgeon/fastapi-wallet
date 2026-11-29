from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.enum import CurrencyEnum
from app.service.models import User, Wallet


def test_user_sees_only_own_wallets(client: TestClient, db_session: Session):
    # Arrange: два пользователя, у каждого свой кошелёк
    user1 = User(login="alice")
    user2 = User(login="darlin")
    db_session.add_all([user1, user2])
    db_session.flush()

    wallet1 = Wallet(name="card", balance=100, user_id=user1.id, currency=CurrencyEnum.SUM)
    wallet2 = Wallet(name="card", balance=1000, user_id=user2.id, currency=CurrencyEnum.SUM)
    db_session.add_all([wallet1, wallet2])
    db_session.commit()

    # Act: запрос от имени user1
    response = client.get("/api/v1/balance", headers={"Authorization": f"Bearer {user1.login}"})

    # Assert
    assert response.status_code == 200
    assert Decimal(str(response.json()["total_balance"])) == Decimal("100")