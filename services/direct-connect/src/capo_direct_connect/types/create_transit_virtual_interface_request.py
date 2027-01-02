"""Generated from Smithy shape ``com.amazonaws.directconnect#CreateTransitVirtualInterfaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.connection_id
    import capo_direct_connect.types.new_transit_virtual_interface


class CreateTransitVirtualInterfaceRequest(TypedDict, closed=True):
    connection_id: "capo_direct_connect.types.connection_id.ConnectionId"
    """<p>The ID of the connection.</p>"""
    new_transit_virtual_interface: "capo_direct_connect.types.new_transit_virtual_interface.NewTransitVirtualInterface"
    """<p>Information about the transit virtual interface.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateTransitVirtualInterfaceRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    import capo_direct_connect.types.new_transit_virtual_interface

    out["newTransitVirtualInterface"] = (
        capo_direct_connect.types.new_transit_virtual_interface._serialize_aws_json_1_1(
            value["new_transit_virtual_interface"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateTransitVirtualInterfaceRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    import capo_direct_connect.types.new_transit_virtual_interface

    out["newTransitVirtualInterface"] = (
        capo_direct_connect.types.new_transit_virtual_interface._serialize_cbor(
            value["new_transit_virtual_interface"]
        )
    )
    return out
