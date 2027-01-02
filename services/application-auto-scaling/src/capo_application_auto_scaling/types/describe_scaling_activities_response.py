"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#DescribeScalingActivitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.scaling_activities
    import capo_application_auto_scaling.types.xml_string


class DescribeScalingActivitiesResponse(TypedDict, closed=True):
    scaling_activities: NotRequired[
        "capo_application_auto_scaling.types.scaling_activities.ScalingActivities"
    ]
    """<p>A list of scaling activity objects.</p>"""
    next_token: NotRequired["capo_application_auto_scaling.types.xml_string.XmlString"]
    """<p>The token required to get the next set of results. This value is <code>null</code> if there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeScalingActivitiesResponse:
    out: DescribeScalingActivitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScalingActivities") is not None:
        import capo_application_auto_scaling.types.scaling_activities

        out["scaling_activities"] = (
            capo_application_auto_scaling.types.scaling_activities._deserialize_aws_json_1_1(
                data["ScalingActivities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
