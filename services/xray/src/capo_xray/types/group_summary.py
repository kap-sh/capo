"""Generated from Smithy shape ``com.amazonaws.xray#GroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.insights_configuration
    import capo_xray.types.string


class GroupSummary(TypedDict, closed=True):
    group_name: NotRequired["capo_xray.types.string.String"]
    """<p>The unique case-sensitive name of the group.</p>"""
    group_arn: NotRequired["capo_xray.types.string.String"]
    """<p>The ARN of the group generated based on the GroupName.</p>"""
    filter_expression: NotRequired["capo_xray.types.string.String"]
    """<p>The filter expression defining the parameters to include traces.</p>"""
    insights_configuration: NotRequired[
        "capo_xray.types.insights_configuration.InsightsConfiguration"
    ]
    """<p>The structure containing configurations related to insights.</p> <ul> <li> <p>The InsightsEnabled boolean can be set to true to enable insights for the group or false to disable insights for the group.</p> </li> <li> <p>The NotificationsEnabled boolean can be set to true to enable insights notifications. Notifications can only be enabled on a group with InsightsEnabled set to true.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupSummary:
    out: GroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    if data.get("GroupARN") is not None:
        out["group_arn"] = data["GroupARN"]
    if data.get("FilterExpression") is not None:
        out["filter_expression"] = data["FilterExpression"]
    if data.get("InsightsConfiguration") is not None:
        import capo_xray.types.insights_configuration

        out["insights_configuration"] = (
            capo_xray.types.insights_configuration._deserialize_json(
                data["InsightsConfiguration"]
            )
        )
    return out
