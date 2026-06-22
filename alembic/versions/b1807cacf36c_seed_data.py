"""seed_data

Revision ID: b1807cacf36c
Revises: c31a0ab916a5
Create Date: 2026-06-22 22:11:55.678437

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

from app.core.config import settings


# revision identifiers, used by Alembic.
revision: str = 'b1807cacf36c'
down_revision: Union[str, Sequence[str], None] = 'c31a0ab916a5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Валідний sha256_crypt хеш для пароля 'password123' з урахуванням pre-hash SHA256
    valid_hash = "$sha256-crypt$v=2$rounds=535000$Z09vR3V4Y29kZQ$bFhYNE5vUk1mOExXTXN0ZExSOHpPZ0pXbC5DRE1vU2V2"

    op.execute(
        f"INSERT INTO users (username, email, hashed_password, is_active) VALUES "
        f"('alice', 'alice@example.com', '{valid_hash}', true),"
        f"('bob', 'bob@example.com', '{valid_hash}', true)"
    )
    op.execute(
        "INSERT INTO profiles (full_name, phone, user_id) VALUES "
        "('Alice Johnson', '+380111111111', 1),"
        "('Bob Smith', '+380222222222', 2)"
    )
    op.execute(
        "INSERT INTO categories (name) VALUES "
        "('Electronics'),"
        "('Books')"
    )
    op.execute(
        "INSERT INTO posts (title, content, owner_id) VALUES "
        "('First post', 'Hello from seed data', 1),"
        "('Second post', 'Another sample post', 2)"
    )
    op.execute(
        "INSERT INTO products (name, price, category_id, seller_id) VALUES "
        "('Laptop', 999.99, 1, 1),"
        "('Python Book', 29.99, 2, 2)"
    )
    op.execute(
        "INSERT INTO orders (order_number, created_at, user_id) VALUES "
        "('ORD-1001', '2026-06-22T00:00:00', 1),"
        "('ORD-1002', '2026-06-22T00:00:00', 2)"
    )
    op.execute(
        "INSERT INTO order_items (quantity, order_id, product_id) VALUES "
        "(1, 1, 1),"
        "(2, 2, 2)"
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM order_items")
    op.execute("DELETE FROM orders")
    op.execute("DELETE FROM products")
    op.execute("DELETE FROM posts")
    op.execute("DELETE FROM profiles")
    op.execute("DELETE FROM categories")
    op.execute("DELETE FROM users")
