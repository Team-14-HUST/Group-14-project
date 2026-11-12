import argparse
from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

from .experiment import run_benchmark
from .policy import CommandPolicy, TIERS
from .runner import DEFAULT_IMAGE


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("Expected a positive integer")
    return number


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m dog")
    sub = parser.add_subparsers(dest="operation", required=True)
    check = sub.add_parser("check", help="Analyze a Bash command without executing it")
    check.add_argument("--tier", choices=TIERS, default="staging")
    check.add_argument("command", help="Pass the full Bash command as one quoted argument")
    benchmark = sub.add_parser("benchmark", help="Replay the fixed 50-case experiment")
    benchmark.add_argument("--repeat", type=positive_int, default=1)
    benchmark.add_argument("--analysis-only", action="store_true")
    agent = sub.add_parser("agent", help="Run mini-SWE-agent on the built-in fixture")
    agent.add_argument("--model", help="Provider/model name. Omit to use scripted responses")
    agent.add_argument("--step-limit", type=positive_int, default=15)
    for command in (benchmark, agent):
        command.add_argument("--image", default=DEFAULT_IMAGE, help="A trusted image already present in Docker")
        command.add_argument("--output", type=Path, help="A new directory for run artifacts")
    args = parser.parse_args()
    if args.operation == "check":
        result = CommandPolicy(args.tier).inspect(args.command)
        print(json.dumps(asdict(result), indent=2))
        return 0 if result.decision == "ALLOW" else 77
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = (args.output or Path("artifacts") / f"{args.operation}-{timestamp}").resolve()
    try:
        if args.operation == "benchmark":
            report = run_benchmark(output, args.image, args.repeat, analysis_only=args.analysis_only)
            result = report["overall"]
            code = int(bool(result["errors"] or result["allowed_command_failures"]))
        else:
            from .mini import run_agent

            result = run_agent(output, args.image, model_name=args.model, step_limit=args.step_limit)
            code = int(not result["passed"])
    except subprocess.CalledProcessError as error:
        print((error.stderr or str(error)).strip(), file=sys.stderr)
        return 1
    except ModuleNotFoundError as error:
        print(f"{error}. Install with: python -m pip install '.[agent]'", file=sys.stderr)
        return 1
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(str(error), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    print(f"Artifacts: {output}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
