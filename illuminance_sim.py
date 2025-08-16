# illuminance_sim.py (patched robust parser for IES LM-63 files)
# Supports Type B and Type C photometry (Type B will be treated as Type C).

def parse_ies(ies_path):
    with open(ies_path, "r") as f:
        lines = [l.strip() for l in f.readlines() if l.strip()]

    # Find TILT line
    try:
        tilt_idx = lines.index("TILT=NONE")
    except ValueError:
        raise ValueError("Invalid IES file: TILT line not found")

    # Next line after TILT=NONE contains lamp and photometry data
    nums = lines[tilt_idx + 1].split()
    if len(nums) < 10:
        raise ValueError("Invalid IES file: insufficient header data")

    # The 10th number is the photometric type (1=A, 2=B, 3=C)
    photometry_type_num = int(nums[9])
    photometry_type = {1: "A", 2: "B", 3: "C"}.get(photometry_type_num, None)

    # Accept B and C; map B to C
    if photometry_type == "B":
        photometry_type = "C"
    elif photometry_type != "C":
        raise ValueError(f"Photometry type {photometry_type} not supported")

    return {"photometry_type": photometry_type}

def run_simulation(ies_path, room_size, lum_positions, planes_spec, out_dir):
    ies = parse_ies(ies_path)
    # placeholder simulation result
    return {"info": f"Simulated with photometry type {ies['photometry_type']}."}
