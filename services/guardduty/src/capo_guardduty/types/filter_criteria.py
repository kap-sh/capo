"""Generated from Smithy shape ``com.amazonaws.guardduty#FilterCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.filter_criterion_list


class FilterCriteria(TypedDict, closed=True):
    filter_criterion: NotRequired[
        "capo_guardduty.types.filter_criterion_list.FilterCriterionList"
    ]
    """<p>Represents a condition that when matched will be added to the response of the operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FilterCriteria) -> dict:
    out: dict = {}
    if "filter_criterion" in value:
        import capo_guardduty.types.filter_criterion_list

        out["filterCriterion"] = (
            capo_guardduty.types.filter_criterion_list._serialize_json(
                value["filter_criterion"]
            )
        )
    return out
