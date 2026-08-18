from datetime import datetime
from decimal import Decimal

from sqlalchemy.orm import Session

from app.enum import CurrencyEnum
from app.models import Operation


def create_operation(
    db: Session,
    wallet_id: int,
    type: str,
    amount: Decimal,
    currency: CurrencyEnum,
    category: str | None = None,
    subcategory: str | None = None,
) -> Operation:
    """
    Создает новую операцию в базе данных
    
    Args:
        db: Сессия базы данных
        wallet_id: Идентификатор кошелька, к которому относится операция
        type: Тип операции (расход, доход или перевод)
        amount: Сумма операции
        currency: Валюта операции
        category: Категория операции (необязательное поле)
        subcategory: Подкатегория операции (необязательное поле)
        
    Returns:
        Созданный объект операции
    """
    # Создаем новый объект операции с указанными параметрами
    operation = Operation(
        wallet_id=wallet_id,  # Идентификатор кошелька
        type=type,  # Тип операции
        amount=amount,  # Сумма операции
        currency=currency,  # Валюта операции
        category=category,  # Категория операции
        subcategory=subcategory,  # Подкатегория операции
    )
    db.add(operation)  # Добавляем операцию в сессию базы данных
    db.flush()  # Применяем изменения к базе данных (но не сохраняем транзакцию)
    return operation  # Возвращаем созданный объект операции

def get_operations_list(
    db: Session,
    wallets_ids: list[int],  # Список идентификаторов кошельков для фильтрации
    date_from: datetime | None,  # Начальная дата для фильтрации (необязательный параметр)
    date_to: datetime | None,  # Конечная дата для фильтрации (необязательный параметр)
) -> list[Operation]:
    """
    Получает список операций из базы данных с фильтрацией по кошелькам и датам
    
    Args:
        db: Сессия базы данных
        wallets_ids: Список идентификаторов кошельков для фильтрации
        date_from: Начальная дата для фильтрации (если указана, возвращаются операции с этой даты и позже)
        date_to: Конечная дата для фильтрации (если указана, возвращаются операции до этой даты включительно)
        
    Returns:
        Список операций, соответствующих критериям фильтрации
    """
    # Начинаем запрос к таблице операций
    # Фильтруем операции по списку идентификаторов кошельков
    query = db.query(Operation).filter(Operation.wallet_id.in_(wallets_ids))

    # Если указана начальная дата - добавляем фильтр по дате создания операции
    if date_from:
        query = query.filter(Operation.created_at >= date_from)

    # Если указана конечная дата - добавляем фильтр по дате создания операции
    if date_to:
        query = query.filter(Operation.created_at <= date_to)

    # Возвращаем все найденные операции
    return query.all()