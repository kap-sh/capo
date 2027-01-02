"""Generated from Smithy shape ``com.amazonaws.devopsguru#CloudFormationHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.analyzed_resource_count
    import capo_devops_guru.types.insight_health
    import capo_devops_guru.types.stack_name


class CloudFormationHealth(TypedDict, closed=True):
    stack_name: NotRequired["capo_devops_guru.types.stack_name.StackName"]
    """<p> The name of the CloudFormation stack. </p>"""
    insight: NotRequired["capo_devops_guru.types.insight_health.InsightHealth"]
    """<p> Information about the health of the Amazon Web Services resources in your account that are specified by an Amazon Web Services CloudFormation stack, including the number of open proactive, open reactive insights, and the Mean Time to Recover (MTTR) of closed insights. </p>"""
    analyzed_resource_count: NotRequired[
        "capo_devops_guru.types.analyzed_resource_count.AnalyzedResourceCount"
    ]
    """<p> Number of resources that DevOps Guru is monitoring in your account that are specified by an Amazon Web Services CloudFormation stack. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CloudFormationHealth:
    out: CloudFormationHealth = {}  # type: ignore[typeddict-item]
    if data.get("StackName") is not None:
        out["stack_name"] = data["StackName"]
    if data.get("Insight") is not None:
        import capo_devops_guru.types.insight_health

        out["insight"] = capo_devops_guru.types.insight_health._deserialize_json(
            data["Insight"]
        )
    if data.get("AnalyzedResourceCount") is not None:
        out["analyzed_resource_count"] = data["AnalyzedResourceCount"]
    return out
