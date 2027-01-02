"""Generated from Smithy shape ``com.amazonaws.directconnect#AllocatePrivateVirtualInterfaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.connection_id
    import capo_direct_connect.types.new_private_virtual_interface_allocation
    import capo_direct_connect.types.owner_account


class AllocatePrivateVirtualInterfaceRequest(TypedDict, closed=True):
    connection_id: "capo_direct_connect.types.connection_id.ConnectionId"
    """<p>The ID of the connection on which the private virtual interface is provisioned.</p>"""
    owner_account: "capo_direct_connect.types.owner_account.OwnerAccount"
    """<p>The ID of the Amazon Web Services account that owns the virtual private interface.</p>"""
    new_private_virtual_interface_allocation: "capo_direct_connect.types.new_private_virtual_interface_allocation.NewPrivateVirtualInterfaceAllocation"
    """<p>Information about the private virtual interface.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllocatePrivateVirtualInterfaceRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    out["ownerAccount"] = value["owner_account"]
    import capo_direct_connect.types.new_private_virtual_interface_allocation

    out["newPrivateVirtualInterfaceAllocation"] = (
        capo_direct_connect.types.new_private_virtual_interface_allocation._serialize_aws_json_1_1(
            value["new_private_virtual_interface_allocation"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AllocatePrivateVirtualInterfaceRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    out["ownerAccount"] = value["owner_account"]
    import capo_direct_connect.types.new_private_virtual_interface_allocation

    out["newPrivateVirtualInterfaceAllocation"] = (
        capo_direct_connect.types.new_private_virtual_interface_allocation._serialize_cbor(
            value["new_private_virtual_interface_allocation"]
        )
    )
    return out
