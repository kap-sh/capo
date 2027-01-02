"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationOverrideSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.date_condition
    import capo_connect.types.hours_of_operation_override_search_condition_list
    import capo_connect.types.string_condition


class HoursOfOperationOverrideSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.hours_of_operation_override_search_condition_list.HoursOfOperationOverrideSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an OR condition.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.hours_of_operation_override_search_condition_list.HoursOfOperationOverrideSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an AND condition.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]
    date_condition: NotRequired["capo_connect.types.date_condition.DateCondition"]
    """<p>A leaf node condition which can be used to specify a date condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HoursOfOperationOverrideSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.hours_of_operation_override_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.hours_of_operation_override_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.hours_of_operation_override_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.hours_of_operation_override_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    if "date_condition" in value:
        import capo_connect.types.date_condition

        out["DateCondition"] = capo_connect.types.date_condition._serialize_json(
            value["date_condition"]
        )
    return out
