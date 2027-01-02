"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteLocalGatewayVirtualInterfaceGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_virtual_interface_group


class DeleteLocalGatewayVirtualInterfaceGroupResult(TypedDict, closed=True):
    local_gateway_virtual_interface_group: NotRequired[
        "capo_ec2.types.local_gateway_virtual_interface_group.LocalGatewayVirtualInterfaceGroup"
    ]
    """<p>Information about the deleted local gateway virtual interface group.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DeleteLocalGatewayVirtualInterfaceGroupResult:
    out: DeleteLocalGatewayVirtualInterfaceGroupResult = {}  # type: ignore[typeddict-item]
    child_local_gateway_virtual_interface_group = el.find(
        "localGatewayVirtualInterfaceGroup"
    )
    if child_local_gateway_virtual_interface_group is not None:
        import capo_ec2.types.local_gateway_virtual_interface_group

        out["local_gateway_virtual_interface_group"] = (
            capo_ec2.types.local_gateway_virtual_interface_group._deserialize_ec2_query(
                child_local_gateway_virtual_interface_group
            )
        )
    return out
