"""Generated from Smithy shape ``com.amazonaws.ec2instanceconnect#SendSerialConsoleSSHPublicKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2_instance_connect.types.request_id
    import capo_ec2_instance_connect.types.success


class SendSerialConsoleSSHPublicKeyResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_ec2_instance_connect.types.request_id.RequestId"]
    """<p>The ID of the request. Please provide this ID when contacting AWS Support for assistance.</p>"""
    success: "capo_ec2_instance_connect.types.success.Success"
    """<p>Is true if the request succeeds and an error otherwise.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SendSerialConsoleSSHPublicKeyResponse:
    out: SendSerialConsoleSSHPublicKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Success") is not None:
        out["success"] = data["Success"]
    else:
        out["success"] = False
    return out
