"""Generated from Smithy shape ``com.amazonaws.storagegateway#DeleteChapCredentialsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.iqn_name
    import capo_storage_gateway.types.target_arn


class DeleteChapCredentialsOutput(TypedDict, closed=True):
    target_arn: NotRequired["capo_storage_gateway.types.target_arn.TargetARN"]
    """<p>The Amazon Resource Name (ARN) of the target.</p>"""
    initiator_name: NotRequired["capo_storage_gateway.types.iqn_name.IqnName"]
    """<p>The iSCSI initiator that connects to the target.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteChapCredentialsOutput:
    out: DeleteChapCredentialsOutput = {}  # type: ignore[typeddict-item]
    if data.get("TargetARN") is not None:
        out["target_arn"] = data["TargetARN"]
    if data.get("InitiatorName") is not None:
        out["initiator_name"] = data["InitiatorName"]
    return out
