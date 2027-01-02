"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetLineageGroupPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.lineage_group_arn
    import capo_sagemaker.types.resource_policy_string


class GetLineageGroupPolicyResponse(TypedDict, closed=True):
    lineage_group_arn: NotRequired[
        "capo_sagemaker.types.lineage_group_arn.LineageGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the lineage group.</p>"""
    resource_policy: NotRequired[
        "capo_sagemaker.types.resource_policy_string.ResourcePolicyString"
    ]
    """<p>The resource policy that gives access to the lineage group in another account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLineageGroupPolicyResponse:
    out: GetLineageGroupPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("LineageGroupArn") is not None:
        out["lineage_group_arn"] = data["LineageGroupArn"]
    if data.get("ResourcePolicy") is not None:
        out["resource_policy"] = data["ResourcePolicy"]
    return out
