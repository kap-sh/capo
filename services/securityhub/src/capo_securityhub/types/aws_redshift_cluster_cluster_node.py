"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRedshiftClusterClusterNode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsRedshiftClusterClusterNode(TypedDict, closed=True):
    node_role: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The role of the node. A node might be a leader node or a compute node.</p>"""
    private_ip_address: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The private IP address of the node.</p>"""
    public_ip_address: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The public IP address of the node.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRedshiftClusterClusterNode) -> dict:
    out: dict = {}
    if "node_role" in value:
        out["NodeRole"] = value["node_role"]
    if "private_ip_address" in value:
        out["PrivateIpAddress"] = value["private_ip_address"]
    if "public_ip_address" in value:
        out["PublicIpAddress"] = value["public_ip_address"]
    return out


def _deserialize_json(data: dict) -> AwsRedshiftClusterClusterNode:
    out: AwsRedshiftClusterClusterNode = {}  # type: ignore[typeddict-item]
    if data.get("NodeRole") is not None:
        out["node_role"] = data["NodeRole"]
    if data.get("PrivateIpAddress") is not None:
        out["private_ip_address"] = data["PrivateIpAddress"]
    if data.get("PublicIpAddress") is not None:
        out["public_ip_address"] = data["PublicIpAddress"]
    return out
