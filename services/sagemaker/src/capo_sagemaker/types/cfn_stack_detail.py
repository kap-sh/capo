"""Generated from Smithy shape ``com.amazonaws.sagemaker#CfnStackDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_stack_id
    import capo_sagemaker.types.cfn_stack_name
    import capo_sagemaker.types.cfn_stack_status_message


class CfnStackDetail(TypedDict, closed=True):
    name: NotRequired["capo_sagemaker.types.cfn_stack_name.CfnStackName"]
    """<p> The name of the CloudFormation stack. </p>"""
    id: NotRequired["capo_sagemaker.types.cfn_stack_id.CfnStackId"]
    """<p> The unique identifier of the CloudFormation stack. </p>"""
    status_message: NotRequired[
        "capo_sagemaker.types.cfn_stack_status_message.CfnStackStatusMessage"
    ]
    """<p> A human-readable message about the stack's current status. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CfnStackDetail:
    out: CfnStackDetail = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
