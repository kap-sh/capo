"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ConditionOverrides``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.range_override


class ConditionOverrides(TypedDict, closed=True):
    range: NotRequired["capo_customer_profiles.types.range_override.RangeOverride"]
    """<p>The relative time period over which data is included in the aggregation for this override.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionOverrides) -> dict:
    out: dict = {}
    if "range" in value:
        import capo_customer_profiles.types.range_override

        out["Range"] = capo_customer_profiles.types.range_override._serialize_json(
            value["range"]
        )
    return out


def _deserialize_json(data: dict) -> ConditionOverrides:
    out: ConditionOverrides = {}  # type: ignore[typeddict-item]
    if data.get("Range") is not None:
        import capo_customer_profiles.types.range_override

        out["range"] = capo_customer_profiles.types.range_override._deserialize_json(
            data["Range"]
        )
    return out
