#!/usr/bin/env python3
"""Calculate production dates or within-date order from an explicit plan."""

import argparse
import json
from collections import defaultdict
from datetime import date, time, timedelta
from pathlib import Path


EXTRA_SLOTS = 2
WEEK = timedelta(days=7)


def calendar_date(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError(f"Usa una fecha AAAA-MM-DD: {value}")
    return parsed


def friday(value):
    day = calendar_date(value)
    if day.weekday() != 4:
        raise ValueError(f"La fecha debe ser viernes: {value}")
    return day


def read_items(config):
    items = config["items"]
    if not isinstance(items, list):
        raise ValueError("items debe ser una lista")
    seen = set()
    for item in items:
        key = item["key"]
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError(f"Clave vacía o repetida: {key}")
        seen.add(key)
        if item["kind"] not in ("vestido", "accesorio"):
            raise ValueError(f"Tipo inválido: {key}")
        calendar_date(item["due"])
        if "item_id" in item:
            item_id = item["item_id"]
            if not isinstance(item_id, str) or not item_id.isdecimal():
                raise ValueError(f"ID inválido: {key}")
    return items


def schedule_dates(config, items, capacity):
    today = calendar_date(config["as_of"])
    include_current_week = config.get("include_current_week", False)
    if type(include_current_week) is not bool:
        raise ValueError("include_current_week debe ser true o false")
    next_monday = today + timedelta(days=7 - today.weekday())
    first = next_monday + timedelta(days=4)
    current_friday = today + timedelta(days=4 - today.weekday())
    if include_current_week and current_friday >= today:
        first = current_friday
    if config.get("first_friday") is not None:
        first = max(first, friday(config["first_friday"]))
    closed = {friday(value) for value in config.get("skip_fridays", [])}
    reservations = config["reserved_dresses"]
    if not isinstance(reservations, list):
        raise ValueError("reserved_dresses debe ser una lista de ocupaciones verificadas fuera de items")
    counts = defaultdict(lambda: {"vestido": 0, "accesorio": 0})
    limits = {"vestido": capacity, "accesorio": EXTRA_SLOTS}
    seen = {item["key"] for item in items}
    for reservation in reservations:
        key = reservation["key"]
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError(f"Ocupación sin clave o repetida: {key}")
        seen.add(key)
        finish = friday(reservation["finish"])
        if finish >= today:
            counts[finish]["vestido"] += 1

    assignments = []
    issues = []
    scheduled_dresses = defaultdict(list)
    movable = []

    def row(item, finish, reason):
        due = calendar_date(item["due"])
        current = item.get("finish")
        margin = (due - finish).days if finish else None
        alert = None
        if margin == 0:
            alert = "margen_cero_por_revisar"
        elif margin is not None and margin < 0:
            alert = "atraso"
        return {
            "key": item["key"],
            "due": item["due"],
            "retailer": item.get("retailer"),
            "current_finish": current,
            "current_time": item.get("current_time"),
            "finish": finish.isoformat() if finish else None,
            "current_margin_days": (due - calendar_date(current)).days if current else None,
            "margin_days": margin,
            "margin_alert": alert,
            "reason": reason,
        }

    def issue(item, reason):
        issues.append({"key": item["key"], "reason": reason})

    for item in items:
        current = calendar_date(item["finish"]) if item.get("finish") is not None else None
        status = (item.get("date_status") or "").strip().casefold()
        if current is not None and current < today:
            assignments.append(row(item, current, "fecha_pasada_conservada"))
            issue(item, "fecha_pasada_sin_confirmar_terminacion")
            continue
        if status == "programada":
            if current is None:
                raise ValueError(f"{item['key']}: fecha Programada sin fin; no se puede verificar el cupo")
            friday(item["finish"])
            counts[current][item["kind"]] += 1
            assignments.append(row(item, current, "programada_conservada"))
            if not verified_local_time(item.get("current_time")):
                issue(item, "programada_sin_hora_verificada")
            elif item["kind"] == "vestido" and item.get("lace_blocked") is not True:
                scheduled_dresses[current].append(item)
            continue
        if current is not None and status != "tentativa":
            raise ValueError(f"{item['key']}: fin vigente sin status Programada o Tentativa verificable")
        if item["kind"] == "vestido":
            if item.get("lace_blocked") is True:
                assignments.append(row(item, None, "bloqueado_por_encaje"))
                issue(item, "bloqueado_por_encaje_riesgo_de_entrega")
                continue
            if item.get("lace_assigned") is None:
                issue(item, "encaje_asignado_no_verificado")
            if not retailer_rank(item)[1]:
                issue(item, "retailer_no_clasificado")
        movable.append(item)

    ordered = sorted(movable, key=date_priority)
    week = first
    for item in ordered:
        kind = item["kind"]
        finish = week
        while finish in closed or counts[finish][kind] >= limits[kind]:
            finish += WEEK
        if kind == "vestido":
            week = finish
        counts[finish][kind] += 1
        result = row(item, finish, "tentativa_recalculada" if item.get("finish") else "nueva_tentativa")
        assignments.append(result)

    sample_priority = config.get("sample_priority", [])
    if not isinstance(sample_priority, list) or any(not isinstance(s, str) or not s.strip() for s in sample_priority):
        raise ValueError("sample_priority debe ser una lista de etiquetas Retailer")
    ranks = {s.strip().casefold(): i for i, s in enumerate(sample_priority, 1)}
    if len(ranks) != len(sample_priority):
        raise ValueError("sample_priority contiene tiendas repetidas")
    priority_review = []
    if ranks:
        # Reorder only the existing tentative dress slots; leave dates and capacity for other kinds intact.
        first_movable = len(assignments) - len(ordered)
        indices = [first_movable + i for i, item in enumerate(ordered) if item["kind"] == "vestido"]
        rank = lambda item: ranks.get((item.get("retailer") or "").strip().casefold())
        dresses = [ordered[i - first_movable] for i in indices]
        before = {assignments[i]["key"]: assignments[i] for i in indices}
        days = [calendar_date(assignments[i]["finish"]) for i in indices]
        candidates = sorted(
            (item for item in dresses
             if rank(item) is not None and item.get("lace_assigned") is True
             and "sample" in {tag.strip().casefold() for tag in (item.get("model") or "").split(",")}),
            key=lambda item: (rank(item), date_priority(item)),
        )
        protected_prefix = 0
        for sample in candidates:
            position = dresses.index(sample)
            for destination in range(protected_prefix, position):
                displaced = dresses[destination:position]
                if all(days[i] == days[i + 1] or days[i + 1] < calendar_date(item["due"])
                       for i, item in enumerate(displaced, destination)):
                    dresses[destination:position + 1] = [sample, *displaced]
                    break
            protected_prefix = max(protected_prefix, dresses.index(sample) + 1)
        after = {}
        for i, day, item in zip(indices, days, dresses):
            original = before[item["key"]]
            result = row(item, day, original["reason"])
            assignments[i] = result
            after[item["key"]] = result
        for sample in candidates:
            key = sample["key"]
            priority_review.append({
                "key": key,
                "rank": rank(sample),
                "before": before[key],
                "after": after[key],
            })

    # Alternatives compare against the base plan and never consume one another's slots.
    alternatives = []
    movable_dresses = {item["key"]: item for item in movable if item["kind"] == "vestido"}
    for before in assignments:
        item = movable_dresses.get(before["key"])
        if item is None or before["margin_days"] >= 0:
            continue
        finish = calendar_date(before["finish"])
        alternatives_for_item = (
            (day, other)
            for day in sorted(scheduled_dresses)
            if first <= day < finish and day not in closed and counts[day]["vestido"] == capacity
            for other in sorted(scheduled_dresses[day], key=date_priority)
            if calendar_date(other["due"]) >= finish
        )
        candidate = next(alternatives_for_item, None)
        if candidate is not None:
            day, other = candidate
            alternatives.append({
                "reason": "intercambio_por_atraso_requiere_aprobacion",
                "urgent_before": before,
                "urgent_after": row(item, day, "intercambio_propuesto"),
                "scheduled_before": row(other, day, "programada_conservada"),
                "scheduled_after": row(other, finish, "intercambio_propuesto"),
            })

    return {
        "assignments": assignments,
        "issues": issues,
        "swap_options": alternatives,
        **({"sample_priority_review": priority_review} if ranks else {}),
        "groups": [
            {
                "finish": day.isoformat(),
                "vestidos": group["vestido"],
                "accesorios": group["accesorio"],
                "lugares_libres_vestidos": 0 if day in closed else max(0, capacity - group["vestido"]),
                "sobrecupo_vestidos": max(0, group["vestido"] - capacity),
                "cerrado": day in closed,
            }
            for day, group in sorted(counts.items())
        ],
    }


def retailer_rank(item):
    retailer = (item.get("retailer") or "").strip().casefold()
    if retailer == "love & lace":
        return 0, True
    if retailer == "guardiola":
        return 2, True
    if not retailer or retailer == "pendiente" or retailer.startswith("colección "):
        return 3, False
    return 1, True


def verified_local_time(value):
    try:
        return time.fromisoformat(value).tzinfo is None
    except (TypeError, ValueError):
        return False


def date_priority(item):
    dress = item["kind"] == "vestido"
    return (
        item["due"],
        dress and item.get("lace_assigned") is not True,
        retailer_rank(item)[0] if dress else 0,
        item.get("item_id", "~"),
    )


def assign_hours(items, capacity):
    by_day = defaultdict(list)
    for item in items:
        by_day[calendar_date(item["finish"])].append(item)

    assignments = []
    for day, group in sorted(by_day.items()):
        for kind, start, limit in (("vestido", 1, capacity), ("accesorio", capacity + 1, EXTRA_SLOTS)):
            ordered = sorted((item for item in group if item["kind"] == kind), key=lambda x: x["due"])
            if len(ordered) > limit:
                raise ValueError(f"{day}: el grupo excede el cupo de {kind}")
            slots = range(start, start + len(ordered))
            reserved = {}
            for item in ordered:
                if "position" not in item:
                    continue
                hour = item["position"]
                if type(hour) is not int or hour not in slots or hour in reserved:
                    raise ValueError(f"{day}: posición inválida o repetida para {item['key']}")
                reserved[hour] = item
            remaining = iter(item for item in ordered if "position" not in item)
            for hour in slots:
                item = reserved[hour] if hour in reserved else next(remaining)
                assignments.append({"key": item["key"], "finish": day.isoformat(), "local_time": f"{hour:02d}:00:00"})
    return {"assignments": assignments}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("fechas", "horas"))
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        config = json.loads(args.input.read_text(encoding="utf-8"))
        if "dress_capacity" not in config:
            raise ValueError("Falta dress_capacity. Pregunta cuántos vestidos por semana quiere programar el usuario")
        capacity = config["dress_capacity"]
        if type(capacity) is not int or not 1 <= capacity <= 23 - EXTRA_SLOTS:
            raise ValueError("Cupo de vestidos fuera de rango")
        items = read_items(config)
        result = schedule_dates(config, items, capacity) if args.mode == "fechas" else assign_hours(items, capacity)
    except (AttributeError, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"No se pudo calcular el plan: {error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
