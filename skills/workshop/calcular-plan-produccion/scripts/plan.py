#!/usr/bin/env python3
"""Calculate production dates or within-date order from an explicit plan."""

import argparse
import json
from collections import defaultdict
from datetime import date, time, timedelta
from pathlib import Path


MAX_POSITION = 23
WEEK = timedelta(days=7)
MIN_DELIVERY_MARGIN_DAYS = 7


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
        if "dress_key" in item:
            dress_key = item["dress_key"]
            if item["kind"] != "accesorio" or (
                dress_key is not None and (not isinstance(dress_key, str) or not dress_key.strip())
            ):
                raise ValueError(f"Vínculo de vestido inválido: {key}")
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
    limits = {"vestido": capacity, "accesorio": accessory_capacity(capacity)}
    issues = []
    seen = {item["key"] for item in items}
    for reservation in reservations:
        key = reservation["key"]
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError(f"Ocupación sin clave o repetida: {key}")
        seen.add(key)
        finish = friday(reservation["finish"])
        if finish >= today:
            counts[finish]["vestido"] += 1
            if finish in closed:
                issues.append({"key": key, "reason": "programada_en_viernes_cerrado"})

    assignments = []
    scheduled_dresses = defaultdict(list)
    movable = []
    linked_accessories = []

    def row(item, finish, reason):
        due = calendar_date(item["due"])
        current = item.get("finish")
        margin = (due - finish).days if finish else None
        alert = None
        if margin == 0:
            alert = "margen_cero_por_revisar"
        elif margin is not None and margin < 0:
            alert = "atraso"
        elif margin is not None and margin < MIN_DELIVERY_MARGIN_DAYS:
            alert = "margen_corto_por_revisar"
        return {
            "key": item["key"],
            **({"dress_key": item["dress_key"]} if "dress_key" in item else {}),
            "due": item["due"],
            "retailer": item.get("retailer"),
            "current_finish": current,
            "current_time": item.get("current_time"),
            "finish": finish.isoformat() if finish else None,
            "current_margin_days": (due - calendar_date(current)).days if current else None,
            "margin_days": margin,
            "margin_alert": alert,
            "requires_margin_approval": alert is not None and reason not in (
                "programada_conservada", "fecha_pasada_conservada",
            ),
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
            if current in closed:
                issue(item, "programada_en_viernes_cerrado")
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
            if material_assigned(item) is None:
                issue(item, "encaje_asignado_no_verificado")
            if not retailer_rank(item)[1]:
                issue(item, "retailer_no_clasificado")
        if "dress_key" in item:
            linked_accessories.append(item)
        elif limits[item["kind"]] == 0:
            assignments.append(row(item, None, "accesorio_sin_posicion_disponible"))
            issue(item, "accesorio_sin_posicion_disponible")
        else:
            movable.append(item)

    ordered = sorted(movable, key=date_priority)
    next_slot = dict.fromkeys(limits, first)
    for item in ordered:
        kind = item["kind"]
        finish = next_slot[kind]
        while finish in closed or counts[finish][kind] >= limits[kind]:
            finish += WEEK
        next_slot[kind] = finish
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
        # A linked accessory inherits the new date, so use the earliest delivery in the set.
        due_by_dress = {item["key"]: calendar_date(item["due"]) for item in dresses}
        for accessory in linked_accessories:
            key = accessory["dress_key"]
            if key in due_by_dress:
                due_by_dress[key] = min(due_by_dress[key], calendar_date(accessory["due"]))
        candidates = sorted(
            (item for item in dresses
             if rank(item) is not None and material_assigned(item) is True
             and "sample" in {tag.strip().casefold() for tag in (item.get("model") or "").split(",")}),
            key=lambda item: (rank(item), date_priority(item)),
        )
        # Protect each reviewed sample's position, not the whole queue before it.
        reviewed_samples = set()
        for sample in candidates:
            position = dresses.index(sample)
            for destination in range(position):
                displaced = dresses[destination:position]
                if all(
                    item["key"] not in reviewed_samples
                    and (days[i] == days[i + 1]
                         or (due_by_dress[item["key"]] - days[i + 1]).days >= MIN_DELIVERY_MARGIN_DAYS)
                    for i, item in enumerate(displaced, destination)
                ):
                    dresses[destination:position + 1] = [sample, *displaced]
                    break
            reviewed_samples.add(sample["key"])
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

    # Resolve links after sample priority has finalized the dresses' dates and order.
    dress_keys = {item["key"] for item in items if item["kind"] == "vestido"}
    dress_rows = {x["key"]: x for x in assignments if x["key"] in dress_keys}
    dress_order = {key: i for i, key in enumerate(dress_rows)}
    for item in sorted(linked_accessories, key=lambda x: dress_order.get(x["dress_key"], len(dress_order))):
        parent = dress_rows.get(item["dress_key"])
        finish = calendar_date(parent["finish"]) if parent and parent["finish"] else None
        if finish is None:
            reason = "accesorio_sin_vestido_verificado"
        elif finish < first or finish in closed:
            reason = "accesorio_fecha_vestido_no_habilitada"
        elif counts[finish]["accesorio"] >= limits["accesorio"]:
            reason = "accesorio_sin_posicion_disponible"
        else:
            counts[finish]["accesorio"] += 1
            assignments.append(row(item, finish, "accesorio_con_vestido"))
            continue
        assignments.append(row(item, None, reason))
        issue(item, reason)
        if parent is not None:
            issue(parent, reason)

    items_by_key = {item["key"]: item for item in items}
    for assignment in assignments:
        item = items_by_key[assignment["key"]]
        if "dress_key" not in item or assignment["reason"] != "programada_conservada":
            continue
        parent = dress_rows.get(item["dress_key"])
        if not parent or not parent["finish"]:
            issue(item, "accesorio_sin_vestido_verificado")
        elif assignment["finish"] != parent["finish"]:
            issue(item, "accesorio_programado_en_otra_fecha")
            issue(parent, "accesorio_programado_en_otra_fecha")

    # Keep the dress/accessory pair intact; alternatives here only move dresses.
    linked_dress_keys = {item["dress_key"] for item in items if "dress_key" in item}
    # Alternatives compare against the base plan and never consume one another's slots.
    alternatives = []
    movable_dresses = {item["key"]: item for item in movable if item["kind"] == "vestido"}
    for before in assignments:
        item = movable_dresses.get(before["key"])
        if item is None or before["key"] in linked_dress_keys or not before["requires_margin_approval"]:
            continue
        finish = calendar_date(before["finish"])
        alternatives_for_item = (
            (day, other)
            for day in sorted(scheduled_dresses)
            if first <= day < finish and day not in closed and counts[day]["vestido"] == capacity
            for other in sorted(scheduled_dresses[day], key=date_priority)
            if other["key"] not in linked_dress_keys and calendar_date(other["due"]) >= finish
        )
        late = before["margin_days"] < 0
        fallback = None
        candidate = None
        for day, other in alternatives_for_item:
            if ((calendar_date(item["due"]) - day).days >= MIN_DELIVERY_MARGIN_DAYS
                    and (calendar_date(other["due"]) - finish).days >= MIN_DELIVERY_MARGIN_DAYS):
                candidate = (day, other)
                break
            if late and fallback is None:
                fallback = (day, other)
        candidate = candidate or fallback
        if candidate is not None:
            day, other = candidate
            alternatives.append({
                "reason": ("intercambio_por_atraso_requiere_aprobacion" if late
                           else "intercambio_por_margen_corto_requiere_aprobacion"),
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


def material_assigned(item):
    # A verified N/A inventory item means lace does not apply, but material is assigned.
    for ref in item.get("lace_refs") or []:
        if str(ref.get("id", "")).isdecimal() and (ref.get("name") or "").strip().casefold() == "n/a":
            return True
    return item.get("lace_assigned")


def date_priority(item):
    dress = item["kind"] == "vestido"
    return (
        item["due"],
        dress and material_assigned(item) is not True,
        retailer_rank(item)[0] if dress else 0,
        item.get("item_id", "~"),
    )


def accessory_capacity(dress_capacity):
    return MAX_POSITION - dress_capacity


def assign_hours(items, capacity):
    by_day = defaultdict(list)
    for item in items:
        by_day[calendar_date(item["finish"])].append(item)

    dress_dates = {item["key"]: item["finish"] for item in items if item["kind"] == "vestido"}
    items_by_key = {item["key"]: item for item in items}
    assignments = []
    issues = []
    for day, group in sorted(by_day.items()):
        dress_positions = {}
        for kind, start, limit in (("vestido", 1, capacity), ("accesorio", capacity + 1, accessory_capacity(capacity))):
            ordered = sorted(
                (item for item in group if item["kind"] == kind),
                key=lambda x: (dress_positions.get(x.get("dress_key"), MAX_POSITION + 1), x["due"]),
            )
            slots = range(start, start + limit)
            reserved = {}
            pending = {}
            for item in ordered:
                if "dress_key" in item and item["dress_key"] not in dress_positions:
                    parent_finish = dress_dates.get(item["dress_key"])
                    pending[item["key"]] = (
                        "accesorio_fecha_distinta_del_vestido"
                        if parent_finish and parent_finish != day.isoformat()
                        else "accesorio_sin_vestido_verificado"
                    )
                if "position" in item:
                    hour = item["position"]
                    if type(hour) is int and hour > MAX_POSITION:
                        pending[item["key"]] = "sin_posicion_disponible"
                        continue
                    if type(hour) is not int or hour not in slots or hour in reserved:
                        raise ValueError(f"{day}: posición inválida o repetida para {item['key']} (máximo 23:00)")
                    reserved[hour] = item
            remaining = iter(item for item in ordered if "position" not in item and item["key"] not in pending)
            for hour in slots:
                item = reserved[hour] if hour in reserved else next(remaining, None)
                if item is None or item["key"] in pending:
                    continue
                assignments.append({"key": item["key"], "finish": day.isoformat(), "local_time": f"{hour:02d}:00:00"})
                if kind == "vestido":
                    dress_positions[item["key"]] = hour
            for item in remaining:
                pending[item["key"]] = "sin_posicion_disponible"
            for key, reason in pending.items():
                assignments.append({"key": key, "finish": day.isoformat(), "local_time": None})
                issues.append({"key": key, "reason": reason})
                dress_key = items_by_key[key].get("dress_key")
                if dress_key in dress_dates:
                    issues.append({"key": dress_key, "related_key": key, "reason": reason})
    return {"assignments": assignments, **({"issues": issues} if issues else {})}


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
        if type(capacity) is not int or not 1 <= capacity <= MAX_POSITION:
            raise ValueError("Cupo de vestidos fuera de rango (1 a 23 posiciones)")
        items = read_items(config)
        result = schedule_dates(config, items, capacity) if args.mode == "fechas" else assign_hours(items, capacity)
    except (AttributeError, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"No se pudo calcular el plan: {error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
