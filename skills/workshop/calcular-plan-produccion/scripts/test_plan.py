import unittest

from plan import assign_hours, schedule_dates


def dress(key, due, **details):
    return {"key": key, "kind": "vestido", "due": due, "retailer": "Guardiola",
            "lace_assigned": False, **details}


class DeliveryMarginTests(unittest.TestCase):
    def schedule(self, items, **options):
        return schedule_dates({
            "as_of": "2027-01-04", "include_current_week": True, "reserved_dresses": [],
            **options,
        }, items, 1)

    def test_new_dates_under_seven_days_require_approval(self):
        for kind in ("vestido", "accesorio"):
            for due, margin, alert in (
                ("2027-01-07", -1, "atraso"),
                ("2027-01-08", 0, "margen_cero_por_revisar"),
                ("2027-01-14", 6, "margen_corto_por_revisar"),
                ("2027-01-15", 7, None),
            ):
                with self.subTest(kind=kind, margin=margin):
                    item = {**dress("item", due), "kind": kind}
                    row, = self.schedule([item])["assignments"]
                    self.assertEqual(row["margin_days"], margin)
                    self.assertEqual(row["margin_alert"], alert)
                    self.assertEqual(row["requires_margin_approval"], margin < 7)

    def test_programada_with_short_margin_is_flagged_without_changing_date(self):
        row, = self.schedule([
            dress("existing", "2027-01-12", finish="2027-01-08", date_status="Programada",
                  current_time="01:00:00"),
        ])["assignments"]
        self.assertEqual(row["finish"], "2027-01-08")
        self.assertEqual(row["margin_alert"], "margen_corto_por_revisar")
        self.assertFalse(row["requires_margin_approval"])

    def test_independent_accessory_can_use_earlier_week_than_dress(self):
        rows = {x["key"]: x for x in self.schedule([
            dress("first", "2027-01-18"), dress("second", "2027-01-20"),
            {"key": "accessory", "kind": "accesorio", "due": "2027-01-21"},
        ])["assignments"]}
        self.assertEqual(rows["second"]["finish"], "2027-01-15")
        self.assertEqual(rows["accessory"]["finish"], "2027-01-08")
        self.assertEqual(rows["accessory"]["margin_days"], 13)

    def test_swap_can_resolve_a_positive_short_margin_without_changing_base(self):
        result = self.schedule([
            dress("urgent", "2027-01-19"),
            dress("existing", "2027-01-22", finish="2027-01-08", date_status="Programada",
                  current_time="01:00:00"),
        ])
        option, = result["swap_options"]
        self.assertEqual(option["urgent_before"]["margin_days"], 4)
        self.assertEqual(option["urgent_after"]["margin_days"], 11)
        self.assertEqual(option["scheduled_after"]["margin_days"], 7)
        self.assertFalse(option["scheduled_after"]["requires_margin_approval"])
        self.assertEqual({x["key"]: x["finish"] for x in result["assignments"]},
                         {"existing": "2027-01-08", "urgent": "2027-01-15"})

    def test_swap_below_the_minimum_is_explicitly_an_exception(self):
        result = self.schedule([
            dress("urgent", "2027-01-12"),
            dress("existing", "2027-01-19", finish="2027-01-08", date_status="Programada",
                  current_time="01:00:00"),
        ])
        option, = result["swap_options"]
        self.assertTrue(option["urgent_after"]["requires_margin_approval"])
        self.assertTrue(option["scheduled_after"]["requires_margin_approval"])

    def test_swap_prefers_meeting_the_minimum_to_an_earlier_exception(self):
        result = self.schedule([
            dress("urgent", "2027-01-26"),
            dress("early", "2027-02-02", finish="2027-01-08", date_status="Programada",
                  current_time="01:00:00"),
            dress("later", "2027-02-05", finish="2027-01-15", date_status="Programada",
                  current_time="01:00:00"),
        ], reserved_dresses=[{"key": "reserve", "finish": "2027-01-22"}])
        option, = result["swap_options"]
        self.assertEqual(option["urgent_before"]["margin_days"], -3)
        self.assertEqual(option["scheduled_after"]["key"], "later")
        self.assertEqual(option["scheduled_after"]["margin_days"], 7)


class SamplePriorityTests(unittest.TestCase):
    def schedule(self, items, capacity=1, priority=("Love & Lace", "Altavista")):
        return schedule_dates({
            "as_of": "2027-01-04", "include_current_week": True,
            "reserved_dresses": [], "sample_priority": list(priority),
        }, items, capacity)

    def test_sample_that_cannot_move_does_not_block_earlier_sample(self):
        items = [
            dress("regular", "2027-01-22"),
            dress("earlier", "2027-01-23", retailer="Altavista", model="SAMPLE", lace_assigned=True),
            dress("later", "2027-02-05", retailer="Love & Lace", model="SAMPLE", lace_assigned=True),
        ]
        rows = {x["key"]: x for x in self.schedule(items)["assignments"]}
        self.assertEqual(rows["later"]["finish"], "2027-01-22")
        self.assertEqual(rows["earlier"]["finish"], "2027-01-08")
        self.assertEqual(rows["regular"]["margin_days"], 7)

    def test_inventory_na_is_assigned_but_no_link_is_not(self):
        items = [
            dress("regular", "2027-01-22"),
            dress("na", "2027-01-23", retailer="Love & Lace", model="SAMPLE", lace_assigned=None,
                  lace_refs=[{"id": "123", "name": "N/A"}]),
            dress("empty", "2027-01-29", retailer="Love & Lace", model="SAMPLE", lace_refs=[]),
        ]
        result = self.schedule(items)
        self.assertEqual([x["key"] for x in result["sample_priority_review"]], ["na"])
        self.assertEqual(result["sample_priority_review"][0]["after"]["finish"], "2027-01-08")
        self.assertNotIn({"key": "na", "reason": "encaje_asignado_no_verificado"}, result["issues"])

    def test_later_store_does_not_displace_higher_priority_same_day(self):
        items = [
            dress("lower", "2027-01-22", retailer="Altavista", model="SAMPLE", lace_assigned=True),
            dress("higher", "2027-01-29", retailer="Love & Lace", model="SAMPLE", lace_assigned=True),
        ]
        rows = self.schedule(items, capacity=2)["assignments"]
        self.assertEqual([x["key"] for x in rows], ["higher", "lower"])

    def test_sample_does_not_shorten_margin_of_a_displaced_linked_accessory(self):
        items = [
            dress("regular", "2027-01-29"),
            dress("sample", "2027-02-05", retailer="Love & Lace", model="SAMPLE", lace_assigned=True),
            {"key": "accessory", "kind": "accesorio", "due": "2027-01-21", "dress_key": "regular"},
        ]
        rows = {x["key"]: x for x in self.schedule(items)["assignments"]}
        self.assertEqual(rows["regular"]["finish"], "2027-01-08")
        self.assertEqual(rows["accessory"]["margin_days"], 13)
        self.assertEqual(rows["sample"]["finish"], "2027-01-15")


class AccessoryCapacityTests(unittest.TestCase):
    def test_independent_accessories_use_remaining_slots_before_requiring_margin_approval(self):
        first_friday = "2027-04-23"
        delivery = "2027-04-30"
        new_accessories = [
            {"key": key, "kind": "accesorio", "due": delivery}
            for key in ("accessory-a", "accessory-b")
        ]
        on_time = (first_friday, 7, None, False)
        needs_review = (delivery, 0, "margen_cero_por_revisar", True)

        for occupied, expected in (
            (15, [on_time, on_time]),
            (16, [on_time, needs_review]),
            (17, [needs_review, needs_review]),
        ):
            with self.subTest(occupied=occupied):
                scheduled = [
                    {"key": f"scheduled-{hour}", "kind": "accesorio", "due": delivery,
                     "finish": first_friday, "date_status": "Programada", "current_time": f"{hour:02d}:00:00"}
                    for hour in range(7, 7 + occupied)
                ]
                result = schedule_dates({
                    "as_of": "2027-04-14", "reserved_dresses": [],
                }, scheduled + new_accessories, 6)

                rows = {row["key"]: row for row in result["assignments"]}
                self.assertCountEqual([
                    (row["finish"], row["margin_days"], row["margin_alert"], row["requires_margin_approval"])
                    for row in (rows[item["key"]] for item in new_accessories)
                ], expected)
                for item in scheduled:
                    row = rows[item["key"]]
                    self.assertEqual(row["finish"], first_friday)
                    self.assertEqual(row["current_time"], item["current_time"])
                    self.assertEqual(row["reason"], "programada_conservada")

    def test_linked_accessory_shares_dress_date_and_flags_its_own_short_margin(self):
        result = schedule_dates({
            "as_of": "2027-01-04", "include_current_week": True, "reserved_dresses": [],
        }, [
            dress("dress", "2027-02-05"),
            {"key": "short", "kind": "accesorio", "due": "2027-01-12", "dress_key": "dress"},
            {"key": "zero", "kind": "accesorio", "due": "2027-01-08", "dress_key": "dress"},
        ], 6)
        rows = {x["key"]: x for x in result["assignments"]}
        self.assertEqual(rows["short"]["finish"], rows["dress"]["finish"])
        self.assertEqual(rows["short"]["margin_alert"], "margen_corto_por_revisar")
        self.assertEqual(rows["zero"]["margin_alert"], "margen_cero_por_revisar")
        self.assertTrue(rows["short"]["requires_margin_approval"])
        self.assertTrue(rows["zero"]["requires_margin_approval"])

    def test_hours_use_every_position_after_the_configured_dress_capacity(self):
        for capacity in (6, 8, 22, 23):
            with self.subTest(capacity=capacity):
                finish = "2027-01-08"
                dresses = [dress("dress", "2027-02-05", finish=finish)]
                accessories = [
                    {"key": f"acc-{i}", "kind": "accesorio", "due": "2027-02-05", "finish": finish}
                    for i in range(24 - capacity)
                ]
                result = assign_hours(dresses + accessories, capacity)

                self.assertEqual(result["assignments"][0]["local_time"], "01:00:00")
                self.assertEqual(
                    [x["local_time"] for x in result["assignments"][1:]],
                    [f"{hour:02d}:00:00" for hour in range(capacity + 1, 24)] + [None],
                )
                self.assertEqual(result["issues"], [
                    {"key": accessories[-1]["key"], "reason": "sin_posicion_disponible"},
                ])

    def test_linked_accessories_use_full_capacity_without_moving_the_dress(self):
        for capacity in (6, 8):
            with self.subTest(capacity=capacity):
                accessories = [
                    {"key": f"acc-{i}", "kind": "accesorio", "due": "2027-02-05", "dress_key": "dress"}
                    for i in range(24 - capacity)
                ]
                result = schedule_dates({
                    "as_of": "2027-01-04", "include_current_week": True, "reserved_dresses": [],
                }, [dress("dress", "2027-02-05")] + accessories, capacity)

                rows = {x["key"]: x for x in result["assignments"]}
                self.assertEqual(rows["dress"]["finish"], "2027-01-08")
                for accessory in accessories[:-1]:
                    self.assertEqual(rows[accessory["key"]]["finish"], rows["dress"]["finish"])
                self.assertIsNone(rows[accessories[-1]["key"]]["finish"])
                self.assertEqual(result["groups"][0]["vestidos"], 1)
                self.assertEqual(result["groups"][0]["accesorios"], 23 - capacity)


if __name__ == "__main__":
    unittest.main()
