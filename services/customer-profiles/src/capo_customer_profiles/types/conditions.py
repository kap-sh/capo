"""Generated from Smithy shape ``com.amazonaws.customerprofiles#Conditions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.object_count
    import capo_customer_profiles.types.range
    import capo_customer_profiles.types.threshold


class Conditions(TypedDict, closed=True):
    range: NotRequired["capo_customer_profiles.types.range.Range"]
    """<p>The relative time period over which data is included in the aggregation.</p>"""
    object_count: NotRequired["capo_customer_profiles.types.object_count.ObjectCount"]
    """<p>The number of profile objects used for the calculated attribute.</p>"""
    threshold: NotRequired["capo_customer_profiles.types.threshold.Threshold"]
    """<p>The threshold for the calculated attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Conditions) -> dict:
    out: dict = {}
    if "range" in value:
        import capo_customer_profiles.types.range

        out["Range"] = capo_customer_profiles.types.range._serialize_json(
            value["range"]
        )
    if "object_count" in value:
        out["ObjectCount"] = value["object_count"]
    if "threshold" in value:
        import capo_customer_profiles.types.threshold

        out["Threshold"] = capo_customer_profiles.types.threshold._serialize_json(
            value["threshold"]
        )
    return out


def _deserialize_json(data: dict) -> Conditions:
    out: Conditions = {}  # type: ignore[typeddict-item]
    if data.get("Range") is not None:
        import capo_customer_profiles.types.range

        out["range"] = capo_customer_profiles.types.range._deserialize_json(
            data["Range"]
        )
    if data.get("ObjectCount") is not None:
        out["object_count"] = data["ObjectCount"]
    if data.get("Threshold") is not None:
        import capo_customer_profiles.types.threshold

        out["threshold"] = capo_customer_profiles.types.threshold._deserialize_json(
            data["Threshold"]
        )
    return out
