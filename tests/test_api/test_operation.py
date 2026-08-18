from decimal import Decimal

from app.models import Wallet


def test_add_expense_success(client, db_session):
    wallet = Wallet(name="card", balance=Decimal("200"))
    db_session.add(wallet)
    db_session.commit()
    db_session.refresh(wallet)

    response = client.post(
        "/api/v1/operations/expense",
        json={
            "wallet_name": "card",
            "amount": 50,
            "description": "Food",
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Expense added"
    assert body["wallet"] == wallet.name
    assert Decimal(str(body["amount"])) == Decimal("50")
    assert Decimal(str(body["new_balance"])) == Decimal("150")
    assert body["description"] == "Food"
