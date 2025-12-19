from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from typing import List

engine = create_async_engine("sqlite+aiosqlite:///mini-orm.db")

session_factory = async_sessionmaker(
    bind=engine, autoflush=False, autocommit=False, expire_on_commit=False
)


class Base(DeclarativeBase):
    __abstract__ = True
    cols_amount = 100

    def __repr__(self) -> str:
        table_column_names = self.__table__.columns.keys()
        res_list: List[str] = []
        for idx, col in enumerate(table_column_names):
            if idx < self.cols_amount:
                res_list.append(f"{col}={getattr(self, col)}")

        return f"<{self.__class__.__name__}: {', '.join(res_list)}>"
