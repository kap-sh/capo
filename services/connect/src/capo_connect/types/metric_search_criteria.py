"""Generated from Smithy shape ``com.amazonaws.connect#MetricSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean_condition
    import capo_connect.types.date_time_condition
    import capo_connect.types.metric_search_condition_list
    import capo_connect.types.string_condition


class MetricSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.metric_search_condition_list.MetricSearchConditionList"
    ]
    """<p>A list of conditions to be met, where at least one condition must be satisfied.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.metric_search_condition_list.MetricSearchConditionList"
    ]
    """<p>A list of conditions that must all be satisfied.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]
    boolean_condition: NotRequired[
        "capo_connect.types.boolean_condition.BooleanCondition"
    ]
    date_time_condition: NotRequired[
        "capo_connect.types.date_time_condition.DateTimeCondition"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.metric_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.metric_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.metric_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.metric_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    if "boolean_condition" in value:
        import capo_connect.types.boolean_condition

        out["BooleanCondition"] = capo_connect.types.boolean_condition._serialize_json(
            value["boolean_condition"]
        )
    if "date_time_condition" in value:
        import capo_connect.types.date_time_condition

        out["DateTimeCondition"] = (
            capo_connect.types.date_time_condition._serialize_json(
                value["date_time_condition"]
            )
        )
    return out
