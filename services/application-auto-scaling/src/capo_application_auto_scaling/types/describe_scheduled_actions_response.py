"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#DescribeScheduledActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.scheduled_actions
    import capo_application_auto_scaling.types.xml_string


class DescribeScheduledActionsResponse(TypedDict, closed=True):
    scheduled_actions: NotRequired[
        "capo_application_auto_scaling.types.scheduled_actions.ScheduledActions"
    ]
    """<p>Information about the scheduled actions.</p>"""
    next_token: NotRequired["capo_application_auto_scaling.types.xml_string.XmlString"]
    """<p>The token required to get the next set of results. This value is <code>null</code> if there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeScheduledActionsResponse:
    out: DescribeScheduledActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScheduledActions") is not None:
        import capo_application_auto_scaling.types.scheduled_actions

        out["scheduled_actions"] = (
            capo_application_auto_scaling.types.scheduled_actions._deserialize_aws_json_1_1(
                data["ScheduledActions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
