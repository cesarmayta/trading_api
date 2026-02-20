from app.infrastructure.database.base import Base
from app.infrastructure.database.session import engine
from app.infrastructure.database import models  # noqa: F401


def run() -> None:
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    run()
