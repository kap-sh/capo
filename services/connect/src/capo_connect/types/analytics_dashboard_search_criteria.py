"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_search_criteria_list
    import capo_connect.types.date_time_condition
    import capo_connect.types.string_condition


class AnalyticsDashboardSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.analytics_dashboard_search_criteria_list.AnalyticsDashboardSearchCriteriaList"
    ]
    """<p>A list of conditions which would be applied together with an <code>OR</code> condition.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.analytics_dashboard_search_criteria_list.AnalyticsDashboardSearchCriteriaList"
    ]
    """<p>A list of conditions which would be applied together with an <code>AND</code> condition.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]
    """<p>A leaf node condition which can be used to specify a string condition.</p> <note> <p>The currently supported values for <code>FieldName</code> are <code>name</code>, <code>description</code>, <code>status</code>, <code>type</code>, <code>createdUser</code>, <code>lastModifiedUser</code>, and <code>ownerId</code>.</p> </note>"""
    date_time_condition: NotRequired[
        "capo_connect.types.date_time_condition.DateTimeCondition"
    ]
    """<p>A leaf node condition which can be used to specify a date and time condition.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsDashboardSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.analytics_dashboard_search_criteria_list

        out["OrConditions"] = (
            capo_connect.types.analytics_dashboard_search_criteria_list.serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.analytics_dashboard_search_criteria_list

        out["AndConditions"] = (
            capo_connect.types.analytics_dashboard_search_criteria_list.serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition.serialize_json(
            value["string_condition"]
        )
    if "date_time_condition" in value:
        import capo_connect.types.date_time_condition

        out["DateTimeCondition"] = (
            capo_connect.types.date_time_condition.serialize_json(
                value["date_time_condition"]
            )
        )
    return out


def deserialize_json(data: dict) -> AnalyticsDashboardSearchCriteria:
    out: AnalyticsDashboardSearchCriteria = {}  # type: ignore[typeddict-item]
    if data.get("OrConditions") is not None:
        import capo_connect.types.analytics_dashboard_search_criteria_list

        out["or_conditions"] = (
            capo_connect.types.analytics_dashboard_search_criteria_list.deserialize_json(
                data["OrConditions"]
            )
        )
    if data.get("AndConditions") is not None:
        import capo_connect.types.analytics_dashboard_search_criteria_list

        out["and_conditions"] = (
            capo_connect.types.analytics_dashboard_search_criteria_list.deserialize_json(
                data["AndConditions"]
            )
        )
    if data.get("StringCondition") is not None:
        import capo_connect.types.string_condition

        out["string_condition"] = capo_connect.types.string_condition.deserialize_json(
            data["StringCondition"]
        )
    if data.get("DateTimeCondition") is not None:
        import capo_connect.types.date_time_condition

        out["date_time_condition"] = (
            capo_connect.types.date_time_condition.deserialize_json(
                data["DateTimeCondition"]
            )
        )
    return out
