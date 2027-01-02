"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingRateProperty``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.json_safe_filter_value_string


class SavingsPlanOfferingRateProperty(TypedDict, closed=True):
    name: NotRequired[
        "capo_savingsplans.types.json_safe_filter_value_string.JsonSafeFilterValueString"
    ]
    """<p>The property name.</p>"""
    value: NotRequired[
        "capo_savingsplans.types.json_safe_filter_value_string.JsonSafeFilterValueString"
    ]
    """<p>The property value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SavingsPlanOfferingRateProperty:
    out: SavingsPlanOfferingRateProperty = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
