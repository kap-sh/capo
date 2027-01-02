"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingRateFilterElement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.filter_values_list
    import capo_savingsplans.types.savings_plan_rate_filter_attribute


class SavingsPlanOfferingRateFilterElement(TypedDict, closed=True):
    name: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_filter_attribute.SavingsPlanRateFilterAttribute"
    ]
    """<p>The filter name.</p>"""
    values: NotRequired["capo_savingsplans.types.filter_values_list.FilterValuesList"]
    """<p>The filter values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanOfferingRateFilterElement) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_savingsplans.types.savings_plan_rate_filter_attribute

        out["name"] = (
            capo_savingsplans.types.savings_plan_rate_filter_attribute._serialize_json(
                value["name"]
            )
        )
    if "values" in value:
        import capo_savingsplans.types.filter_values_list

        out["values"] = capo_savingsplans.types.filter_values_list._serialize_json(
            value["values"]
        )
    return out
