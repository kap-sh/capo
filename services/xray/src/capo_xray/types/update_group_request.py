"""Generated from Smithy shape ``com.amazonaws.xray#UpdateGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.filter_expression
    import capo_xray.types.group_arn
    import capo_xray.types.group_name
    import capo_xray.types.insights_configuration


class UpdateGroupRequest(TypedDict, closed=True):
    group_name: NotRequired["capo_xray.types.group_name.GroupName"]
    """<p>The case-sensitive name of the group.</p>"""
    group_arn: NotRequired["capo_xray.types.group_arn.GroupARN"]
    """<p>The ARN that was generated upon creation.</p>"""
    filter_expression: NotRequired["capo_xray.types.filter_expression.FilterExpression"]
    """<p>The updated filter expression defining criteria by which to group traces.</p>"""
    insights_configuration: NotRequired[
        "capo_xray.types.insights_configuration.InsightsConfiguration"
    ]
    """<p>The structure containing configurations related to insights.</p> <ul> <li> <p>The InsightsEnabled boolean can be set to true to enable insights for the group or false to disable insights for the group.</p> </li> <li> <p>The NotificationsEnabled boolean can be set to true to enable insights notifications for the group. Notifications can only be enabled on a group with InsightsEnabled set to true.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGroupRequest) -> dict:
    out: dict = {}
    if "group_name" in value:
        out["GroupName"] = value["group_name"]
    if "group_arn" in value:
        out["GroupARN"] = value["group_arn"]
    if "filter_expression" in value:
        out["FilterExpression"] = value["filter_expression"]
    if "insights_configuration" in value:
        import capo_xray.types.insights_configuration

        out["InsightsConfiguration"] = (
            capo_xray.types.insights_configuration._serialize_json(
                value["insights_configuration"]
            )
        )
    return out
