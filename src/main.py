import argparse
from runner import load, run


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workflow", help="Path to workflow JSON file")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    try:
        workflow = load(args.workflow)
    except FileNotFoundError:
        print(f"🚨 File not found: {args.workflow}")
        return
    except Exception as e:
        print(f"🚨 Failed to load workflow: {e}")
        return

    if args.dry_run:
        print(f"✅ {len(workflow.steps)} step(s) validated OK")
        return

    try:
        run(workflow)
    except Exception as e:
        print(f"\n{e}")


if __name__ == "__main__":
    main()
