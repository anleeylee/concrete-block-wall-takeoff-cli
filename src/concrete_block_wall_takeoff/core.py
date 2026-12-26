"""Multi-wall CMU block, mortar and core-fill takeoff."""
from collections import defaultdict
import math


def parse_openings(text):
    if not str(text).strip():
        return []
    openings = []
    for item in str(text).split(";"):
        width, height = item.split(",")
        openings.append((float(width), float(height)))
    return openings


def calculate_wall(wall):
    length = float(wall["length_ft"])
    height = float(wall["height_ft"])
    face_length = float(wall.get("face_length_in", 16))
    face_height = float(wall.get("face_height_in", 8))
    waste = float(wall.get("waste_pct", 5))
    filled_ratio = float(wall.get("filled_ratio", 1))
    grout_per_block = float(wall["grout_yd3_per_block"])
    coverage80 = float(wall["mortar_blocks_per_80lb_bag"])
    coverage60 = float(wall["mortar_blocks_per_60lb_bag"])
    courses = int(wall.get("bond_beam_courses", 0) or 0)
    if min(length, height, face_length, face_height, grout_per_block, coverage80, coverage60) <= 0:
        raise ValueError("Wall dimensions, grout volume and mortar coverage must be positive")
    if not 0 <= waste <= 100 or not 0 <= filled_ratio <= 1 or courses < 0:
        raise ValueError("Invalid waste, filled_ratio or bond_beam_courses")
    gross = length * height
    opening_area = 0.0
    for width, opening_height in wall.get("openings", []):
        if width <= 0 or opening_height <= 0:
            raise ValueError("Opening dimensions must be positive")
        opening_area += width * opening_height
    if opening_area >= gross:
        raise ValueError("Openings must leave a positive net wall area")
    net = gross - opening_area
    unit_face_area = (face_length / 12.0) * (face_height / 12.0)
    base_blocks = net / unit_face_area
    waste_adjusted = base_blocks * (1 + waste / 100.0)
    total_blocks = math.ceil(waste_adjusted - 1e-12)
    bond_beam_blocks = math.ceil(length * 12.0 / face_length - 1e-12) * courses
    if bond_beam_blocks > total_blocks:
        raise ValueError("bond_beam_blocks cannot exceed total wall blocks")
    grout = total_blocks * filled_ratio * grout_per_block
    mortar80_exact = total_blocks / coverage80
    mortar60_exact = total_blocks / coverage60
    grout80_exact = grout * 27.0 / 0.60
    return {"project_id": wall["project_id"], "wall_id": wall["wall_id"], "gross_area_sqft": round(gross, 6),
            "opening_area_sqft": round(opening_area, 6), "net_area_sqft": round(net, 6),
            "face_length_in": face_length, "face_height_in": face_height, "base_blocks_exact": round(base_blocks, 6),
            "waste_pct": waste, "waste_adjusted_blocks_exact": round(waste_adjusted, 6), "total_blocks": total_blocks,
            "bond_beam_courses": courses, "bond_beam_blocks": bond_beam_blocks, "filled_ratio": filled_ratio,
            "filled_block_equivalents": round(total_blocks * filled_ratio, 6), "grout_yd3_per_filled_block": grout_per_block,
            "grout_yd3": round(grout, 6), "grout_80lb_bags_exact": round(grout80_exact, 6),
            "mortar_80lb_bags_exact": round(mortar80_exact, 6), "mortar_60lb_bags_exact": round(mortar60_exact, 6),
            "grout_80lb_bags": math.ceil(grout80_exact - 1e-12),
            "mortar_80lb_bags": math.ceil(mortar80_exact - 1e-12), "mortar_60lb_bags": math.ceil(mortar60_exact - 1e-12)}


def batch_takeoff(walls, waste_override=None):
    grouped = defaultdict(list)
    order = []
    for wall in walls:
        if waste_override is not None:
            wall = dict(wall)
            wall["waste_pct"] = waste_override
        if wall["project_id"] not in grouped:
            order.append(wall["project_id"])
        grouped[wall["project_id"]].append(wall)
    details, summaries = [], []
    for project_id in order:
        rows = [calculate_wall(w) for w in grouped[project_id]]
        details.extend(rows)
        summaries.append({"project_id": project_id, "wall_count": len(rows),
                          "gross_area_sqft": round(sum(r["gross_area_sqft"] for r in rows), 6),
                          "opening_area_sqft": round(sum(r["opening_area_sqft"] for r in rows), 6),
                          "net_area_sqft": round(sum(r["net_area_sqft"] for r in rows), 6),
                          "total_blocks": sum(r["total_blocks"] for r in rows),
                          "bond_beam_blocks": sum(r["bond_beam_blocks"] for r in rows),
                          "filled_block_equivalents": round(sum(r["filled_block_equivalents"] for r in rows), 6),
                          "grout_yd3": round(sum(r["grout_yd3"] for r in rows), 6),
                          "grout_80lb_bags": math.ceil(sum(r["grout_80lb_bags_exact"] for r in rows) - 1e-12),
                          "mortar_80lb_bags": math.ceil(sum(r["mortar_80lb_bags_exact"] for r in rows) - 1e-12),
                          "mortar_60lb_bags": math.ceil(sum(r["mortar_60lb_bags_exact"] for r in rows) - 1e-12)})
    return summaries, details
