"""Generated from Smithy shape ``com.amazonaws.directconnect#AssociateHostedConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.connection_id


class AssociateHostedConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_direct_connect.types.connection_id.ConnectionId"
    """<p>The ID of the hosted connection.</p>"""
    parent_connection_id: "capo_direct_connect.types.connection_id.ConnectionId"
    """<p>The ID of the interconnect or the LAG.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateHostedConnectionRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    out["parentConnectionId"] = value["parent_connection_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateHostedConnectionRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    out["parentConnectionId"] = value["parent_connection_id"]
    return out
