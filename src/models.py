from pydantic import BaseModel


class Step(BaseModel):
    action: str
    settings: dict


class Workflow(BaseModel):
    variables: dict = {}
    steps: list[Step]
