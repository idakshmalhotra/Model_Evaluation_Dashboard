from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db_session
from app.services.experiment_service import ExperimentService


DBSessionDep = Annotated[Session, Depends(get_db_session)]


def get_experiment_service(db: DBSessionDep) -> ExperimentService:
    return ExperimentService(db)


ExperimentServiceDep = Annotated[ExperimentService, Depends(get_experiment_service)]
