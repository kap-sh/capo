"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#DescribeScalableTargetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.scalable_targets
    import capo_application_auto_scaling.types.xml_string


class DescribeScalableTargetsResponse(TypedDict, closed=True):
    scalable_targets: NotRequired[
        "capo_application_auto_scaling.types.scalable_targets.ScalableTargets"
    ]
    """<p>The scalable targets that match the request parameters.</p>"""
    next_token: NotRequired["capo_application_auto_scaling.types.xml_string.XmlString"]
    """<p>The token required to get the next set of results. This value is <code>null</code> if there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeScalableTargetsResponse:
    out: DescribeScalableTargetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScalableTargets") is not None:
        import capo_application_auto_scaling.types.scalable_targets

        out["scalable_targets"] = (
            capo_application_auto_scaling.types.scalable_targets._deserialize_aws_json_1_1(
                data["ScalableTargets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
