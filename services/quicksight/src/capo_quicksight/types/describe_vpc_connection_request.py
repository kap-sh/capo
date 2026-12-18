"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeVPCConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.vpc_connection_resource_id_unrestricted


class DescribeVPCConnectionRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID of the account that contains the VPC connection that you want described.</p>"""
    vpc_connection_id: "capo_quicksight.types.vpc_connection_resource_id_unrestricted.VPCConnectionResourceIdUnrestricted"
    """<p>The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeVPCConnectionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeVPCConnectionRequest:
    out: DescribeVPCConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("VPCConnectionId") is not None:
        out["vpc_connection_id"] = data["VPCConnectionId"]
    else:
        out["vpc_connection_id"] = ""
    return out
