from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from app.api.deps import ExperimentServiceDep
from app.schemas.experiment import ExperimentCreate, ExperimentRead, PromptRead

router = APIRouter(prefix="/experiments", tags=["experiments"])


@router.post("", response_model=ExperimentRead, status_code=status.HTTP_201_CREATED)
def create_experiment(payload: ExperimentCreate, service: ExperimentServiceDep) -> ExperimentRead:
    experiment = service.create_experiment(payload)
    return ExperimentRead.model_validate(experiment)


@router.get("", response_model=list[ExperimentRead], status_code=status.HTTP_200_OK)
def list_experiments(service: ExperimentServiceDep) -> list[ExperimentRead]:
    experiments = service.list_experiments()
    return [ExperimentRead.model_validate(item) for item in experiments]


@router.get("/{experiment_id}", response_model=ExperimentRead, status_code=status.HTTP_200_OK)
def get_experiment(experiment_id: UUID, service: ExperimentServiceDep) -> ExperimentRead:
    experiment = service.get_experiment(experiment_id)
    if experiment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Experiment not found")
    return ExperimentRead.model_validate(experiment)


@router.get("/{experiment_id}/prompts", response_model=list[PromptRead], status_code=status.HTTP_200_OK)
def get_prompts_for_experiment(experiment_id: UUID, service: ExperimentServiceDep) -> list[PromptRead]:
    prompts = service.get_prompts_for_experiment(experiment_id)
    if prompts is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Experiment not found")
    return [PromptRead.model_validate(item) for item in prompts]
