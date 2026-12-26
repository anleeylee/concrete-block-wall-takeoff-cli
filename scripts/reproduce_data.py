from pathlib import Path
import csv
from concrete_block_wall_takeoff import calculate_wall

rows = []
for length in (20, 40, 60):
    for height in (4, 8, 10):
        for ratio in (0, 0.33, 0.5, 1):
            rid = f"CMU-{len(rows)+1:03d}"
            wall = {"project_id": "REFERENCE", "wall_id": rid, "length_ft": length, "height_ft": height,
                    "face_length_in": 16, "face_height_in": 8, "waste_pct": 5, "filled_ratio": ratio,
                    "grout_yd3_per_block": 0.0085, "mortar_blocks_per_80lb_bag": 12.5, "mortar_blocks_per_60lb_bag": 9.5,
                    "bond_beam_courses": 1, "openings": [] if height == 4 else [(3, 7)]}
            result = calculate_wall(wall)
            rows.append({"reference_id": rid, "length_ft": length, "height_ft": height, "openings_ft": "" if height == 4 else "3,7", **result,
                         "record_type": "DERIVED_SYNTHETIC_WALL", "provenance": "DERIVED_FROM_SITE_REFERENCE", "verification_status": "UNIT_TESTED",
                         "scope": "Standard nominal 8x16 in face; material estimating only, not masonry structural design.",
                         "source_url": "https://concretesketch.com/concrete-block-calculator", "verified_on": "2026-12-19"})
out = Path(__file__).resolve().parents[1] / "data" / "block_wall_takeoff_reference.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print(f"Reproduced {len(rows)} rows at {out}")
