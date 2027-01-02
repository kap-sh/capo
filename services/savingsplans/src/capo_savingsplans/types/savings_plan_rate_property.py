"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanRateProperty``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.json_safe_filter_value_string
    import capo_savingsplans.types.savings_plan_rate_property_key


class SavingsPlanRateProperty(TypedDict, closed=True):
    name: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_property_key.SavingsPlanRatePropertyKey"
    ]
    """<p>The property name.</p>"""
    value: NotRequired[
        "capo_savingsplans.types.json_safe_filter_value_string.JsonSafeFilterValueString"
    ]
    """<p>The property value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SavingsPlanRateProperty:
    out: SavingsPlanRateProperty = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_savingsplans.types.savings_plan_rate_property_key

        out["name"] = (
            capo_savingsplans.types.savings_plan_rate_property_key._deserialize_json(
                data["name"]
            )
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
