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
def _serialize_json(value: DescribeVPCConnectionRequest) -> dict:
    out: dict = {}
    return out
