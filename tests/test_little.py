from app.little import little_measurements, little_interpretation, SEGMENTS, SEGMENT_LABELS, CONTACTS

def test_little_sums_five_interproximal_displacements_from_ten_anatomical_points():
    points = {}
    expected = [5, 2, 5, 4, 5]
    for i, distance in enumerate(expected, start=1):
        points[f"P{i}_M"] = (i * 20, 0)
        points[f"P{i}_D"] = (i * 20 + distance, 0)
    segments, total = little_measurements(points)
    assert len(segments) == 5
    assert list(segments.values()) == expected
    assert total == 21

def test_little_does_not_report_total_with_missing_anatomical_point():
    points = {f"P{i}_{side}": (i * 10, 0) for i in range(1, 6) for side in ("M", "D")}
    points.pop("P3_D")
    segments, total = little_measurements(points)
    assert len(segments) == 4
    assert total is None

def test_little_returns_zero_when_each_contact_pair_coincides():
    points = {f"P{i}_{side}": (10 * i, 10) for i in range(1, 6) for side in ("M", "D")}
    for i in range(1, 6):
        points[f"P{i}_D"] = points[f"P{i}_M"]
    segments, total = little_measurements(points)
    assert len(segments) == 5
    assert total == 0

def test_little_interpretation_requires_mandibular_arch_and_calibration():
    assert "Sin irregularidad" in little_interpretation(0, "Inferior")
    assert "mínima" in little_interpretation(2.5, "Inferior")
    assert "moderada" in little_interpretation(5, "Inferior")
    assert "severa" in little_interpretation(8, "Inferior")
    assert "muy severa" in little_interpretation(10, "Inferior")
    assert "Descriptivo" in little_interpretation(2, "Superior")
    assert "Incompleto" in little_interpretation(None, "Inferior")

def test_little_segments_follow_the_requested_fdi_surface_sequence():
    assert [name for name, _, _ in SEGMENT_LABELS.items()] == ["Inferior", "Superior"]
    assert SEGMENT_LABELS["Inferior"] == ["33M–32D", "32M–31D", "31M–41M", "41D–42M", "42D–43M"]
    assert SEGMENT_LABELS["Superior"] == ["23M–22D", "22M–21D", "21M–11M", "11D–12M", "12D–13M"]
    assert [name for name, _, _ in SEGMENTS] == ["P1", "P2", "P3", "P4", "P5"]
    assert [key for key, _ in CONTACTS] == [
        "P1_M", "P1_D", "P2_M", "P2_D", "P3_M",
        "P3_D", "P4_M", "P4_D", "P5_M", "P5_D"
    ]
