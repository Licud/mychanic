# Mychanic Architecture

## Overview

Mychanic is a generic workflow runner. It accepts a JSON workflow — either as a file path or a raw JSON string — describing a sequence of steps, and executes them in order. The goal is to replace bespoke deployment scripts with a single engine driven by a workflow.

## Project Structure

```
mychanic/
├── src/
│   ├── main.py          # Entry point, CLI argument handling
│   ├── runner.py        # Loads workflow, resolves variables, dispatches actions
│   ├── models.py        # Pydantic models for workflow JSON structure
│   └── actions/
│       ├── copy.py
│       ├── create_folder.py
│       ├── delete.py
│       ├── delete_all_except.py
│       ├── delete_matching.py
│       ├── extract_all_zips.py
│       ├── extract_zip.py
│       └── run_command.py
├── workflow.json         # Example workflow
├── iisdeploy2.json       # Example IIS deployment workflow
└── .vscode/
    └── launch.json
```

## How It Works

1. `main.py` accepts a workflow file path or raw JSON string as a CLI argument
2. `runner.py` loads and parses it into a `Workflow` object via Pydantic
3. Variables are resolved — any `%variable_name%` tokens in settings are substituted
4. Each step is dispatched to its matching action function
5. Steps run in order, stopping at the first failure

## Workflow JSON Structure

```json
{
  "variables": {
    "staging": "C:/deploy/staging",
    "production": "C:/deploy/production"
  },
  "steps": [
    {
      "action": "copy",
      "settings": {
        "source": "%staging%/service",
        "destination": "%production%/Service"
      }
    }
  ]
}
```

`variables` is optional. Any value in `settings` can reference a variable using `%variable_name%` syntax.

## Available Actions

### `delete`
Deletes a file or folder. Skips silently if path doesn't exist.
```json
{ "path": "C:/some/folder" }
```

### `delete_all_except`
Deletes everything in a folder except the specified item(s).
```json
{ "path": "C:/deploy/staging", "keep": "artifacts.zip" }
{ "path": "C:/deploy/staging", "keep": ["file1.zip", "file2.zip"] }
```

### `delete_matching`
Deletes files in a folder matching a pattern, with optional exclusions.
```json
{ "path": "C:/deploy/staging", "pattern": "*.zip", "skip": ["keep_this.zip"] }
```

### `extract_zip`
Extracts a zip file. Destination defaults to the zip's parent folder.
```json
{ "path": "C:/deploy/staging/artifacts.zip", "destination": "C:/deploy/staging" }
```

### `extract_all_zips`
Extracts all zip files in a folder to subfolders, then deletes the zips.
```json
{ "path": "C:/deploy/staging", "skip": ["artifacts.zip"] }
```

### `copy`
Copies a file or folder. Creates destination if it doesn't exist.
```json
{ "source": "C:/deploy/staging/service", "destination": "C:/deploy/production/Service" }
```

### `create_folder`
Creates a folder, including any missing parent folders.
```json
{ "path": "C:/deploy/production/Service" }
```

### `run_command`
Runs a shell command. Use `ignore_errors` to continue if the command fails.
```json
{ "command": "iisreset /stop" }
{ "command": "C:/app/Service.exe -u", "ignore_errors": true }
```

## Adding a New Action

1. Create `src/actions/my_action.py` with a `run(settings: dict)` function
2. Register it in `runner.py`:
```python
from actions import my_action

ACTIONS = {
    ...
    "my_action": my_action.run,
}
```
