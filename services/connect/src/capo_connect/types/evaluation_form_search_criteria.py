"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean_condition
    import capo_connect.types.date_time_condition
    import capo_connect.types.evaluation_form_search_condition_list
    import capo_connect.types.number_condition
    import capo_connect.types.string_condition


class EvaluationFormSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.evaluation_form_search_condition_list.EvaluationFormSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an OR condition.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.evaluation_form_search_condition_list.EvaluationFormSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an AND condition.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]
    number_condition: NotRequired["capo_connect.types.number_condition.NumberCondition"]
    boolean_condition: NotRequired[
        "capo_connect.types.boolean_condition.BooleanCondition"
    ]
    """<p>Boolean search condition.</p>"""
    date_time_condition: NotRequired[
        "capo_connect.types.date_time_condition.DateTimeCondition"
    ]
    """<p>Datetime search condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.evaluation_form_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.evaluation_form_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.evaluation_form_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.evaluation_form_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    if "number_condition" in value:
        import capo_connect.types.number_condition

        out["NumberCondition"] = capo_connect.types.number_condition._serialize_json(
            value["number_condition"]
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
