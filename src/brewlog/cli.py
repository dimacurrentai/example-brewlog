"""Command line entry point: ``brewlog add | list | stats``."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone

from . import storage
from .enums import BrewMethod, Roast
from .models import Brew
from .stats import format_seconds, summarize


def cmd_add(args: argparse.Namespace) -> int:
    brew = Brew(
        method=BrewMethod(args.method),
        roast=Roast(args.roast),
        seconds=args.seconds,
        dose_g=args.dose,
        logged_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        notes=args.notes,
    )
    storage.append(storage.default_path(), brew)
    print(f"Logged {brew.method_label} ({brew.roast.value}), {brew.seconds}s")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    brews = storage.load(storage.default_path())
    if args.method:
        brews = [b for b in brews if b.method_label == args.method]
    if not brews:
        print("No brews logged yet.")
        return 0
    for b in brews:
        print(
            f"{b.logged_at}  {b.method_label:<13} {b.roast.value:<7} "
            f"{b.dose_g:>5.1f}g {b.seconds:>5}s  {b.notes}".rstrip()
        )
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    summary = summarize(storage.load(storage.default_path()))
    if args.json:
        print(json.dumps(summary, indent=2))
        return 0
    if not summary["count"]:
        print("No brews logged yet.")
        return 0
    print(f"Brews: {summary['count']}")
    print(f"Average brew time: {format_seconds(summary['avg_seconds'])}")
    print("By method:")
    for label, m in summary["by_method"].items():
        print(f"  {label:<13} {m['count']:>3}  avg {format_seconds(m['avg_seconds'])}")
    print("By roast:")
    for roast, n in summary["by_roast"].items():
        print(f"  {roast:<13} {n:>3}")
    return 0


def _positive_int(text: str) -> int:
    value = int(text)
    if value <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return value


def _positive_float(text: str) -> float:
    value = float(text)
    if value <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="brewlog", description="Log coffee brews.")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="log a brew")
    add.add_argument("--method", required=True, choices=[m.value for m in BrewMethod])
    add.add_argument("--roast", default=Roast.MEDIUM.value, choices=[r.value for r in Roast])
    add.add_argument("--seconds", required=True, type=_positive_int, help="brew time in seconds")
    add.add_argument("--dose", required=True, type=_positive_float, help="coffee dose in grams")
    add.add_argument("--notes", default="")
    add.set_defaults(func=cmd_add)

    ls = sub.add_parser("list", help="show logged brews")
    ls.add_argument("--method", choices=[m.value for m in BrewMethod], help="only this method")
    ls.set_defaults(func=cmd_list)

    st = sub.add_parser("stats", help="show counts and average brew times")
    st.add_argument("--json", action="store_true", help="machine-readable output")
    st.set_defaults(func=cmd_stats)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)
