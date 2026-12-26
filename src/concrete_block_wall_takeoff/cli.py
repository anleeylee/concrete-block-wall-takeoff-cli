import argparse
import csv
import json
from pathlib import Path
from .core import batch_takeoff, parse_openings


def read_walls(path):
    walls = []
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            face_length = float(row.get("face_length_in") or 16)
            face_height = float(row.get("face_height_in") or 8)
            standard_face = face_length == 16 and face_height == 8
            if not standard_face and (not row.get("grout_yd3_per_block") or not row.get("mortar_blocks_per_80lb_bag") or not row.get("mortar_blocks_per_60lb_bag")):
                raise ValueError("Custom block faces require explicit grout and mortar coverage ratings")
            walls.append({"project_id": row["project_id"], "wall_id": row["wall_id"],
                          "length_ft": float(row["length_ft"]), "height_ft": float(row["height_ft"]),
                          "face_length_in": face_length, "face_height_in": face_height,
                          "waste_pct": float(row.get("waste_pct") or 5), "filled_ratio": float(row.get("filled_ratio") or 1),
                          "grout_yd3_per_block": float(row.get("grout_yd3_per_block") or 0.0085),
                          "mortar_blocks_per_80lb_bag": float(row.get("mortar_blocks_per_80lb_bag") or 12.5),
                          "mortar_blocks_per_60lb_bag": float(row.get("mortar_blocks_per_60lb_bag") or 9.5),
                          "bond_beam_courses": int(row.get("bond_beam_courses") or 0),
                          "openings": parse_openings(row.get("openings_ft", ""))})
    return walls


def main(argv=None):
    parser = argparse.ArgumentParser(description="Batch CMU block, mortar and grout takeoff")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--waste", type=float, default=None, help="Optional override for every wall's waste_pct")
    args = parser.parse_args(argv)
    summaries, _ = batch_takeoff(read_walls(args.input), args.waste)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    if args.format == "json":
        output.write_text(json.dumps(summaries, indent=2), encoding="utf-8")
    else:
        with output.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(summaries[0]))
            writer.writeheader()
            writer.writerows(summaries)
    print(f"Wrote {len(summaries)} project summaries to {output}")


if __name__ == "__main__":
    main()
