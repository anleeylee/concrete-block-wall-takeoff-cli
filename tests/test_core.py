import unittest
from concrete_block_wall_takeoff import batch_takeoff, calculate_wall


def wall(wall_id="W1", project="P", length=20, height=4):
    return {"project_id": project, "wall_id": wall_id, "length_ft": length, "height_ft": height,
            "face_length_in": 16, "face_height_in": 8, "waste_pct": 0, "filled_ratio": 1,
            "grout_yd3_per_block": 0.0085, "mortar_blocks_per_80lb_bag": 12.5,
            "mortar_blocks_per_60lb_bag": 9.5, "bond_beam_courses": 0, "openings": []}


class BlockWallTests(unittest.TestCase):
    def test_concretesketch_worked_example(self):
        item = wall(length=40, height=8)
        item.update(waste_pct=5, openings=[(3, 7)])
        result = calculate_wall(item)
        self.assertEqual(result["net_area_sqft"], 299)
        self.assertEqual(result["total_blocks"], 354)
        self.assertEqual(result["mortar_80lb_bags"], 29)
        self.assertEqual(result["mortar_60lb_bags"], 38)
        self.assertAlmostEqual(result["grout_yd3"], 3.009)

    def test_custom_face_uses_supplied_ratings(self):
        item = wall(length=10, height=4)
        item.update(face_height_in=4, filled_ratio=0.5, grout_yd3_per_block=0.006)
        result = calculate_wall(item)
        self.assertEqual(result["total_blocks"], 90)
        self.assertAlmostEqual(result["grout_yd3"], 0.27)

    def test_openings_cannot_consume_wall(self):
        item = wall(length=5, height=4)
        item["openings"] = [(4, 6)]
        with self.assertRaisesRegex(ValueError, "positive net"):
            calculate_wall(item)

    def test_mortar_rounds_at_project_procurement_boundary(self):
        summaries, details = batch_takeoff([wall("A"), wall("B")])
        self.assertEqual(details[0]["mortar_80lb_bags"], 8)
        self.assertEqual(details[1]["mortar_80lb_bags"], 8)
        self.assertEqual(summaries[0]["total_blocks"], 180)
        self.assertEqual(summaries[0]["mortar_80lb_bags"], 15)


if __name__ == "__main__":
    unittest.main()
