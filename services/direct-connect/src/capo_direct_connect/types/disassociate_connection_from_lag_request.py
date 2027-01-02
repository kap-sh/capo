"""Generated from Smithy shape ``com.amazonaws.directconnect#DisassociateConnectionFromLagRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.connection_id
    import capo_direct_connect.types.lag_id


class DisassociateConnectionFromLagRequest(TypedDict, closed=True):
    connection_id: "capo_direct_connect.types.connection_id.ConnectionId"
    """<p>The ID of the connection.</p>"""
    lag_id: "capo_direct_connect.types.lag_id.LagId"
    """<p>The ID of the LAG.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateConnectionFromLagRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    out["lagId"] = value["lag_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateConnectionFromLagRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    out["lagId"] = value["lag_id"]
    return out
