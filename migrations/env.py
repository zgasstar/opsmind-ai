"""Alembic environment for OpsMind AI.

- Reads DATABASE_URL from .env (never hard-code credentials in alembic.ini).
- Imports every model so autogenerate can see all tables.
- Only manages the application schemas listed in MANAGED_SCHEMAS.
"""
import os
from logging.config import fileConfig

from alembic import context
from dotenv import load_dotenv
from sqlalchemy import engine_from_config, pool

# ---------------------------------------------------------------------------
# Models: import ALL model modules here so they register on Base.metadata.
# When you add a new model file, add its import below.
# ---------------------------------------------------------------------------
from core.database import Base
from modules.chat.models.models_chat_sessions import ChatSessions  # noqa: F401
from modules.chat.models.models_chat_messages import ChatMessages  # noqa: F401
from modules.documents.models.models_document import Document  # noqa: F401
from modules.documents.models.models_document_chunk import DocumentChunk  # noqa: F401

load_dotenv()

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

database_url = os.getenv("DATABASE_URL")
if not database_url:
    raise RuntimeError("DATABASE_URL is not set. Copy .env.example to .env and fill it in.")
config.set_main_option("sqlalchemy.url", database_url.replace("%", "%%"))

target_metadata = Base.metadata

# Schemas owned by this application. Anything else in the database is ignored.
MANAGED_SCHEMAS = {"chat", "rag"}


def include_name(name, type_, parent_names):
    """Limit autogenerate to our own schemas."""
    if type_ == "schema":
        return name in MANAGED_SCHEMAS
    return True


def run_migrations_offline() -> None:
    """Generate SQL without connecting to the database (`alembic upgrade head --sql`)."""
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_schemas=True,
        include_name=include_name,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations against a live database."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_schemas=True,
            include_name=include_name,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
