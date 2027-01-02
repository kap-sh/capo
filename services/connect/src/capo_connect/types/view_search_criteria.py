"""Generated from Smithy shape ``com.amazonaws.connect#ViewSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.string_condition
    import capo_connect.types.view_search_condition_list
    import capo_connect.types.view_status
    import capo_connect.types.view_type


class ViewSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.view_search_condition_list.ViewSearchConditionList"
    ]
    """<p>A list of conditions to be met, where at least one condition must be satisfied.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.view_search_condition_list.ViewSearchConditionList"
    ]
    """<p>A list of conditions that must all be satisfied.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]
    view_type_condition: NotRequired["capo_connect.types.view_type.ViewType"]
    """<p>A condition that filters views by their type.</p>"""
    view_status_condition: NotRequired["capo_connect.types.view_status.ViewStatus"]
    """<p>A condition that filters views by their status.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ViewSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.view_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.view_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.view_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.view_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    if "view_type_condition" in value:
        import capo_connect.types.view_type

        out["ViewTypeCondition"] = capo_connect.types.view_type._serialize_json(
            value["view_type_condition"]
        )
    if "view_status_condition" in value:
        import capo_connect.types.view_status

        out["ViewStatusCondition"] = capo_connect.types.view_status._serialize_json(
            value["view_status_condition"]
        )
    return out
