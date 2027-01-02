"""Generated from Smithy shape ``com.amazonaws.guardduty#FilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.long_value
    import capo_guardduty.types.non_empty_string


class FilterCondition(TypedDict, closed=True):
    equals_value: NotRequired["capo_guardduty.types.non_empty_string.NonEmptyString"]
    """<p>Represents an <i>equal</i> <b/> condition to be applied to a single field when querying for scan entries.</p>"""
    greater_than: NotRequired["capo_guardduty.types.long_value.LongValue"]
    """<p>Represents a <i>greater than</i> condition to be applied to a single field when querying for scan entries.</p>"""
    less_than: NotRequired["capo_guardduty.types.long_value.LongValue"]
    """<p>Represents a <i>less than</i> condition to be applied to a single field when querying for scan entries.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FilterCondition) -> dict:
    out: dict = {}
    if "equals_value" in value:
        out["equalsValue"] = value["equals_value"]
    if "greater_than" in value:
        out["greaterThan"] = value["greater_than"]
    if "less_than" in value:
        out["lessThan"] = value["less_than"]
    return out
