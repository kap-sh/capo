"""Generated from Smithy shape ``com.amazonaws.directconnect#AssociateVirtualInterfaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.connection_id
    import capo_direct_connect.types.virtual_interface_id


class AssociateVirtualInterfaceRequest(TypedDict, closed=True):
    virtual_interface_id: (
        "capo_direct_connect.types.virtual_interface_id.VirtualInterfaceId"
    )
    """<p>The ID of the virtual interface.</p>"""
    connection_id: "capo_direct_connect.types.connection_id.ConnectionId"
    """<p>The ID of the LAG or connection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateVirtualInterfaceRequest) -> dict:
    out: dict = {}
    out["virtualInterfaceId"] = value["virtual_interface_id"]
    out["connectionId"] = value["connection_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateVirtualInterfaceRequest) -> dict:
    out: dict = {}
    out["virtualInterfaceId"] = value["virtual_interface_id"]
    out["connectionId"] = value["connection_id"]
    return out
