#!/usr/bin/env python3
"""Find a free dress position without changing any existing assignment."""

import argparse
import json
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path


def iso(value):
    day = date.fromisoformat(value)
    if day.isoformat() != value:
        raise ValueError("Usa fechas AAAA-MM-DD")
    return day


def check(config):
    today, due = iso(config["as_of"]), iso(config["due"])
    capacity = config["dress_capacity"]
    margin = config.get("margin_days", 7)
    current = config.get("include_current_week", False)
    if type(capacity) is not int or not 1 <= capacity <= 23:
        raise ValueError("Indica un cupo de vestidos entre 1 y 23")
    if type(margin) is not int or margin < 0 or type(current) is not bool:
        raise ValueError("Margen o inclusión de la semana actual inválidos")
    if config["coverage_complete"] is not True:
        return {"status": "no_verificable", "reason": "Lectura de ocupación incompleta"}

    first = today + timedelta(days=4 - today.weekday())
    if not current or first < today:
        first += timedelta(days=7)
    last = due - timedelta(days=margin)
    closed = {iso(day) for day in config["skip_fridays"]}
    positions = defaultdict(set)
    seen = set()
    for row in config["occupied"]:
        key, finish, pos = row["key"], iso(row["finish"]), row["position"]
        if not isinstance(key, str) or not key or key in seen:
            return {"status": "no_verificable", "reason": "ID vacío o duplicado"}
        seen.add(key)
        if finish < first or finish > last:
            continue
        if (finish.weekday() != 4 or type(pos) is not int
                or not 1 <= pos <= capacity or pos in positions[finish]):
            return {"status": "no_verificable", "reason": "Posición fuera del cupo o duplicada",
                    "finish": finish.isoformat(), "key": key}
        positions[finish].add(pos)

    weeks, suggestion = [], None
    day = first
    while day <= last:
        busy = positions[day]
        free = [n for n in range(1, capacity + 1) if n not in busy] if day not in closed else []
        weeks.append({"finish": day.isoformat(), "occupied": len(busy),
                      "capacity": capacity, "free": len(free), "closed": day in closed})
        if free:
            suggestion = {"finish": day.isoformat(), "position": free[0],
                          "margin_days": (due - day).days, "occupied": len(busy)}
        day += timedelta(days=7)
    return {"status": "cabe_sin_mover" if suggestion else "sin_cupo_directo",
            "first_friday": first.isoformat(), "latest_finish": last.isoformat(),
            "suggestion": suggestion, "weeks": weeks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (KeyError, OSError, TypeError, ValueError) as exc:
        parser.exit(2, f"Entrada inválida: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
