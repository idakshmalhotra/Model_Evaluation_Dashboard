from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.experiment import Experiment, Prompt, Response
from app.schemas.experiment import ExperimentCreate, PromptCreate


class ExperimentService:
    def __init__(self, db: Session):
        self.db = db

    def create_experiment(self, payload: ExperimentCreate) -> Experiment:
        experiment = Experiment(name=payload.name, description=payload.description)
        self.db.add(experiment)
        self.db.commit()
        self.db.refresh(experiment)
        return experiment

    def list_experiments(self) -> list[Experiment]:
        query = select(Experiment).options(joinedload(Experiment.prompts))
        return list(self.db.scalars(query).unique())

    def get_experiment(self, experiment_id: UUID) -> Experiment | None:
        query = (
            select(Experiment)
            .where(Experiment.id == experiment_id)
            .options(
                joinedload(Experiment.prompts)
                .joinedload(Prompt.responses)
                .joinedload(Response.evaluations)
            )
        )
        return self.db.scalar(query)

    def create_prompt(self, payload: PromptCreate) -> Prompt | None:
        experiment = self.db.get(Experiment, payload.experiment_id)
        if not experiment:
            return None

        prompt = Prompt(experiment_id=payload.experiment_id, content=payload.content)
        self.db.add(prompt)
        self.db.commit()
        self.db.refresh(prompt)
        return prompt

    def get_prompts_for_experiment(self, experiment_id: UUID) -> list[Prompt] | None:
        experiment_exists = self.db.get(Experiment, experiment_id)
        if not experiment_exists:
            return None

        query = (
            select(Prompt)
            .where(Prompt.experiment_id == experiment_id)
            .options(joinedload(Prompt.responses).joinedload(Response.evaluations))
        )
        return list(self.db.scalars(query).unique())
