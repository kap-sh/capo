"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingProperty``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.json_safe_filter_value_string
    import capo_savingsplans.types.savings_plan_offering_property_key


class SavingsPlanOfferingProperty(TypedDict, closed=True):
    name: NotRequired[
        "capo_savingsplans.types.savings_plan_offering_property_key.SavingsPlanOfferingPropertyKey"
    ]
    """<p>The property name.</p>"""
    value: NotRequired[
        "capo_savingsplans.types.json_safe_filter_value_string.JsonSafeFilterValueString"
    ]
    """<p>The property value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SavingsPlanOfferingProperty:
    out: SavingsPlanOfferingProperty = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_savingsplans.types.savings_plan_offering_property_key

        out["name"] = (
            capo_savingsplans.types.savings_plan_offering_property_key._deserialize_json(
                data["name"]
            )
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
