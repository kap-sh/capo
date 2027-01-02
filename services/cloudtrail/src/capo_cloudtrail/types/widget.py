"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Widget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.query_alias
    import capo_cloudtrail.types.query_parameters
    import capo_cloudtrail.types.query_statement
    import capo_cloudtrail.types.view_properties_map


class Widget(TypedDict, closed=True):
    query_alias: NotRequired["capo_cloudtrail.types.query_alias.QueryAlias"]
    """<p>The query alias used to identify the query for the widget. </p>"""
    query_statement: NotRequired["capo_cloudtrail.types.query_statement.QueryStatement"]
    """<p> The SQL query statement for the widget. </p>"""
    query_parameters: NotRequired[
        "capo_cloudtrail.types.query_parameters.QueryParameters"
    ]
    """<p> The query parameters for the widget. </p>"""
    view_properties: NotRequired[
        "capo_cloudtrail.types.view_properties_map.ViewPropertiesMap"
    ]
    """<p> The view properties for the widget. For more information about view properties, see <a href="https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-widget-properties.html"> View properties for widgets </a> in the <i>CloudTrail User Guide</i>.. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Widget:
    out: Widget = {}  # type: ignore[typeddict-item]
    if data.get("QueryAlias") is not None:
        out["query_alias"] = data["QueryAlias"]
    if data.get("QueryStatement") is not None:
        out["query_statement"] = data["QueryStatement"]
    if data.get("QueryParameters") is not None:
        import capo_cloudtrail.types.query_parameters

        out["query_parameters"] = (
            capo_cloudtrail.types.query_parameters._deserialize_aws_json_1_1(
                data["QueryParameters"]
            )
        )
    if data.get("ViewProperties") is not None:
        import capo_cloudtrail.types.view_properties_map

        out["view_properties"] = (
            capo_cloudtrail.types.view_properties_map._deserialize_aws_json_1_1(
                data["ViewProperties"]
            )
        )
    return out
