"""Estimate one month of token spend. JSON decimal strings preserve sub-cent costs."""

import argparse
import json
import re
from decimal import Decimal, localcontext


def amount(text):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", text):
        raise argparse.ArgumentTypeError("use a nonnegative decimal such as 0.025")
    return Decimal(text)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Estimate monthly spend using the same average token mix for every attempt."
    )
    parser.add_argument("--tasks", required=True, type=int, help="monthly tasks before retries")
    parser.add_argument("--input-tokens", required=True, type=int, help="input tokens per attempt")
    parser.add_argument("--output-tokens", required=True, type=int, help="output tokens per attempt")
    parser.add_argument("--input-per-million", required=True, type=amount, help="price per million input tokens")
    parser.add_argument("--output-per-million", required=True, type=amount, help="price per million output tokens")
    parser.add_argument("--attempts", type=amount, default=Decimal(1), help="mean attempts per task including the first")
    parser.add_argument("--fixed", type=amount, default=Decimal(0), help="fixed cost per month")
    parser.add_argument("--currency", default="USD", help="three-letter currency label, no conversion")
    parser.add_argument("--accepted", type=int, help="tasks with an accepted result this month")
    args = parser.parse_args()
    if min(args.tasks, args.input_tokens, args.output_tokens) < 0:
        parser.error("task and token counts must be nonnegative")
    if args.attempts < 1:
        parser.error("--attempts must be at least 1")
    if args.accepted is not None and not 0 <= args.accepted <= args.tasks:
        parser.error("--accepted must be between zero and --tasks")
    if not re.fullmatch(r"[A-Za-z]{3}", args.currency):
        parser.error("--currency must be a three-letter code")
    return args


def estimate(args):
    with localcontext() as ctx:
        # Allow enough digits for both products, token scaling and fixed cost.
        ctx.prec = 20 + sum(len(format(x, "f")) if isinstance(x, Decimal) else len(str(x))
                            for x in vars(args).values())
        cost = (args.input_tokens * args.input_per_million
                + args.output_tokens * args.output_per_million) / 1_000_000
        attempts = args.tasks * args.attempts
        variable = attempts * cost
        total = variable + args.fixed
        # Only this final ratio can have a repeating decimal expansion.
        ctx.prec = 16
        per_accepted = total / args.accepted if args.accepted else None
    return {
        "currency": args.currency.upper(),
        "assumptions": {
            "monthly_tasks": args.tasks,
            "attempts_per_task": args.attempts,
            "input_tokens_per_attempt": args.input_tokens,
            "output_tokens_per_attempt": args.output_tokens,
            "input_per_million": args.input_per_million,
            "output_per_million": args.output_per_million,
            "accepted_tasks": args.accepted,
        },
        "cost_per_attempt": cost,
        "expected_monthly_attempts": attempts,
        "monthly_variable_cost": variable,
        "monthly_fixed_cost": args.fixed,
        "monthly_total": total,
        "cost_per_accepted_task": per_accepted,
    }


if __name__ == "__main__":
    print(json.dumps(estimate(parse_args()), indent=2, default=lambda x: format(x, "f")))
