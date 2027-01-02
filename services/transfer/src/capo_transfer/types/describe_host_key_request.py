"""Generated from Smithy shape ``com.amazonaws.transfer#DescribeHostKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.host_key_id
    import capo_transfer.types.server_id


class DescribeHostKeyRequest(TypedDict, closed=True):
    server_id: "capo_transfer.types.server_id.ServerId"
    """<p>The identifier of the server that contains the host key that you want described.</p>"""
    host_key_id: "capo_transfer.types.host_key_id.HostKeyId"
    """<p>The identifier of the host key that you want described.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeHostKeyRequest) -> dict:
    out: dict = {}
    out["ServerId"] = value["server_id"]
    out["HostKeyId"] = value["host_key_id"]
    return out
