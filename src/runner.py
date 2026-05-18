import json
from models import Workflow
from actions import delete, delete_all_except, extract_zip, extract_all_zips, copy, create_folder, delete_matching, run_command

ACTIONS = {
    "delete": delete.run,
    "delete_all_except": delete_all_except.run,
    "extract_zip": extract_zip.run,
    "extract_all_zips": extract_all_zips.run,
    "copy": copy.run,
    "create_folder": create_folder.run,
    "delete_matching": delete_matching.run,
    "run_command": run_command.run,
}


def resolve(value, variables: dict):
    if isinstance(value, str):
        for key, val in variables.items():
            value = value.replace(f"%{key}%", val)
        return value
    if isinstance(value, list):
        return [resolve(item, variables) for item in value]
    if isinstance(value, dict):
        return {k: resolve(v, variables) for k, v in value.items()}
    return value


def run(workflow: Workflow) -> None:
    for i, step in enumerate(workflow.steps, start=1):
        print(f"\n[{i}/{len(workflow.steps)}] {step.action}")

        if step.action not in ACTIONS:
            raise Exception(f"🚨 Unknown action: '{step.action}'")

        try:
            settings = resolve(step.settings, workflow.variables)
            ACTIONS[step.action](settings)
        except Exception as e:
            raise Exception(f"🚨 Step {i} ({step.action}) failed: {e}")


def load(source: str) -> Workflow:
    if source.strip().startswith("{"):
        data = json.loads(source)
    else:
        with open(source) as f:
            data = json.load(f)
    return Workflow(**data)
