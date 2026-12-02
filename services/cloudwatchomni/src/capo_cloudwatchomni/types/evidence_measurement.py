"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvidenceMeasurement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.measurement_quantity
    import capo_cloudwatchomni.types.measurement_statistic
    import capo_cloudwatchomni.types.measurement_transform
    import capo_cloudwatchomni.types.measurement_unit


class EvidenceMeasurement(TypedDict, closed=True):
    quantity: NotRequired[
        "capo_cloudwatchomni.types.measurement_quantity.MeasurementQuantity"
    ]
    """What was measured. Absent on a metric anomaly, where the anomaly itself already names the metric."""
    statistic: NotRequired[
        "capo_cloudwatchomni.types.measurement_statistic.MeasurementStatistic"
    ]
    """How the quantity was aggregated, as a CloudWatch statistic name — "Sum", "Average", "Maximum", "Minimum", "SampleCount" or a percentile. Absent when nothing aggregated the figure in CloudWatch's sense, as on a derived error rate or request rate."""
    unit: NotRequired["capo_cloudwatchomni.types.measurement_unit.MeasurementUnit"]
    """Unit of currentValue, expectedValue, expectedLower and expectedUpper. On a metric anomaly this is the unit CloudWatch published the metric as, so it is absent when the metric was published without one, and on a counted statistic, which has no unit."""
    transform: NotRequired[
        "capo_cloudwatchomni.types.measurement_transform.MeasurementTransform"
    ]
    """Transform applied before comparison. Absent when the raw value was compared."""
    current_value: NotRequired["float"]
    """The value observed in this window."""
    expected_value: NotRequired["float"]
    """The point prediction. Absent when the detector produces a band instead."""
    expected_lower: NotRequired["float"]
    """Lower bound of the expected range. Absent when the detector produces a point prediction instead, or bounds only the other side."""
    expected_upper: NotRequired["float"]
    """Upper bound of the expected range. Absent when the detector produces a point prediction instead, or bounds only the other side."""
    threshold: NotRequired["float"]
    """The value the comparison had to cross for this detector to fire, in the same unit as currentValue. Distinct from expectedLower and expectedUpper, which describe the learned normal range: a detector can fire on a boundary it chose rather than on the edge of that range. Absent whenever the band itself was the boundary, which is every anomaly but a trace one today."""
    sample_count: NotRequired["int"]
    """How many units the figures were computed over — calls for an error rate, turns for a per-turn quantity, events for a log count, buckets for a volume drop. A rate alone cannot distinguish 5 failures in 20 calls from 5 in 20,000."""
    period_minutes: NotRequired["int"]
    """Minutes the figures cover: the aggregation bucket width on most detectors, and the elapsed span of the episode so far on detectors that report running totals."""
    baseline_is_new: NotRequired["bool"]
    """True when the expectation came from a newly learned, still-thin baseline, so the comparison is less reliable than usual."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvidenceMeasurement) -> dict:
    out: dict = {}
    if "quantity" in value:
        out["quantity"] = value["quantity"]
    if "statistic" in value:
        out["statistic"] = value["statistic"]
    if "unit" in value:
        out["unit"] = value["unit"]
    if "transform" in value:
        out["transform"] = value["transform"]
    if "current_value" in value:
        out["currentValue"] = value["current_value"]
    if "expected_value" in value:
        out["expectedValue"] = value["expected_value"]
    if "expected_lower" in value:
        out["expectedLower"] = value["expected_lower"]
    if "expected_upper" in value:
        out["expectedUpper"] = value["expected_upper"]
    if "threshold" in value:
        out["threshold"] = value["threshold"]
    if "sample_count" in value:
        out["sampleCount"] = value["sample_count"]
    if "period_minutes" in value:
        out["periodMinutes"] = value["period_minutes"]
    if "baseline_is_new" in value:
        out["baselineIsNew"] = value["baseline_is_new"]
    return out


def deserialize_cbor(data: dict) -> EvidenceMeasurement:
    out: EvidenceMeasurement = {}  # type: ignore[typeddict-item]
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    if data.get("statistic") is not None:
        out["statistic"] = data["statistic"]
    if data.get("unit") is not None:
        out["unit"] = data["unit"]
    if data.get("transform") is not None:
        out["transform"] = data["transform"]
    if data.get("currentValue") is not None:
        out["current_value"] = float(data["currentValue"])
    if data.get("expectedValue") is not None:
        out["expected_value"] = float(data["expectedValue"])
    if data.get("expectedLower") is not None:
        out["expected_lower"] = float(data["expectedLower"])
    if data.get("expectedUpper") is not None:
        out["expected_upper"] = float(data["expectedUpper"])
    if data.get("threshold") is not None:
        out["threshold"] = float(data["threshold"])
    if data.get("sampleCount") is not None:
        out["sample_count"] = data["sampleCount"]
    if data.get("periodMinutes") is not None:
        out["period_minutes"] = data["periodMinutes"]
    if data.get("baselineIsNew") is not None:
        out["baseline_is_new"] = data["baselineIsNew"]
    return out
