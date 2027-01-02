"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsFilterSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_boolean_filter_condition
    import capo_connect.types.analytics_filter_search_criteria_list
    import capo_connect.types.analytics_metric_filter_condition
    import capo_connect.types.analytics_number_filter_condition
    import capo_connect.types.analytics_string_filter_condition
    import capo_connect.types.analytics_tag_filter_condition


class AnalyticsFilterSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria_list.AnalyticsFilterSearchCriteriaList"
    ]
    """<p>Criteria of which at least one must match.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria_list.AnalyticsFilterSearchCriteriaList"
    ]
    """<p>Criteria that must all match.</p>"""
    number_condition: NotRequired[
        "capo_connect.types.analytics_number_filter_condition.AnalyticsNumberFilterCondition"
    ]
    """<p>A condition on a number value.</p>"""
    string_condition: NotRequired[
        "capo_connect.types.analytics_string_filter_condition.AnalyticsStringFilterCondition"
    ]
    """<p>A condition on a string value.</p>"""
    boolean_condition: NotRequired[
        "capo_connect.types.analytics_boolean_filter_condition.AnalyticsBooleanFilterCondition"
    ]
    """<p>A condition on a boolean value.</p>"""
    metric_condition: NotRequired[
        "capo_connect.types.analytics_metric_filter_condition.AnalyticsMetricFilterCondition"
    ]
    """<p>A condition on a metric value.</p>"""
    tag_condition: NotRequired[
        "capo_connect.types.analytics_tag_filter_condition.AnalyticsTagFilterCondition"
    ]
    """<p>A condition on resource tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsFilterSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.analytics_filter_search_criteria_list

        out["OrConditions"] = (
            capo_connect.types.analytics_filter_search_criteria_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.analytics_filter_search_criteria_list

        out["AndConditions"] = (
            capo_connect.types.analytics_filter_search_criteria_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "number_condition" in value:
        import capo_connect.types.analytics_number_filter_condition

        out["NumberCondition"] = (
            capo_connect.types.analytics_number_filter_condition._serialize_json(
                value["number_condition"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.analytics_string_filter_condition

        out["StringCondition"] = (
            capo_connect.types.analytics_string_filter_condition._serialize_json(
                value["string_condition"]
            )
        )
    if "boolean_condition" in value:
        import capo_connect.types.analytics_boolean_filter_condition

        out["BooleanCondition"] = (
            capo_connect.types.analytics_boolean_filter_condition._serialize_json(
                value["boolean_condition"]
            )
        )
    if "metric_condition" in value:
        import capo_connect.types.analytics_metric_filter_condition

        out["MetricCondition"] = (
            capo_connect.types.analytics_metric_filter_condition._serialize_json(
                value["metric_condition"]
            )
        )
    if "tag_condition" in value:
        import capo_connect.types.analytics_tag_filter_condition

        out["TagCondition"] = (
            capo_connect.types.analytics_tag_filter_condition._serialize_json(
                value["tag_condition"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsFilterSearchCriteria:
    out: AnalyticsFilterSearchCriteria = {}  # type: ignore[typeddict-item]
    if data.get("OrConditions") is not None:
        import capo_connect.types.analytics_filter_search_criteria_list

        out["or_conditions"] = (
            capo_connect.types.analytics_filter_search_criteria_list._deserialize_json(
                data["OrConditions"]
            )
        )
    if data.get("AndConditions") is not None:
        import capo_connect.types.analytics_filter_search_criteria_list

        out["and_conditions"] = (
            capo_connect.types.analytics_filter_search_criteria_list._deserialize_json(
                data["AndConditions"]
            )
        )
    if data.get("NumberCondition") is not None:
        import capo_connect.types.analytics_number_filter_condition

        out["number_condition"] = (
            capo_connect.types.analytics_number_filter_condition._deserialize_json(
                data["NumberCondition"]
            )
        )
    if data.get("StringCondition") is not None:
        import capo_connect.types.analytics_string_filter_condition

        out["string_condition"] = (
            capo_connect.types.analytics_string_filter_condition._deserialize_json(
                data["StringCondition"]
            )
        )
    if data.get("BooleanCondition") is not None:
        import capo_connect.types.analytics_boolean_filter_condition

        out["boolean_condition"] = (
            capo_connect.types.analytics_boolean_filter_condition._deserialize_json(
                data["BooleanCondition"]
            )
        )
    if data.get("MetricCondition") is not None:
        import capo_connect.types.analytics_metric_filter_condition

        out["metric_condition"] = (
            capo_connect.types.analytics_metric_filter_condition._deserialize_json(
                data["MetricCondition"]
            )
        )
    if data.get("TagCondition") is not None:
        import capo_connect.types.analytics_tag_filter_condition

        out["tag_condition"] = (
            capo_connect.types.analytics_tag_filter_condition._deserialize_json(
                data["TagCondition"]
            )
        )
    return out
