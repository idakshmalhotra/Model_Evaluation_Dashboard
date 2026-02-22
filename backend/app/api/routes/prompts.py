from fastapi import APIRouter, HTTPException, status

from app.api.deps import ExperimentServiceDep
from app.schemas.experiment import PromptCreate, PromptRead

router = APIRouter(prefix="/prompts", tags=["prompts"])


@router.post("", response_model=PromptRead, status_code=status.HTTP_201_CREATED)
def create_prompt(payload: PromptCreate, service: ExperimentServiceDep) -> PromptRead:
    prompt = service.create_prompt(payload)
    if prompt is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Experiment not found")
    return PromptRead.model_validate(prompt)
