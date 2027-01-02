"""Generated from Smithy shape ``com.amazonaws.ec2#AssociatedTargetNetwork``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.associated_network_type
    import capo_ec2.types.string


class AssociatedTargetNetwork(TypedDict, closed=True):
    network_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the subnet.</p>"""
    network_type: NotRequired[
        "capo_ec2.types.associated_network_type.AssociatedNetworkType"
    ]
    """<p>The target network type.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssociatedTargetNetwork:
    out: AssociatedTargetNetwork = {}  # type: ignore[typeddict-item]
    child_network_id = el.find("networkId")
    if child_network_id is not None:
        out["network_id"] = str(child_network_id.text or "")
    child_network_type = el.find("networkType")
    if child_network_type is not None:
        import capo_ec2.types.associated_network_type

        out["network_type"] = (
            capo_ec2.types.associated_network_type._deserialize_ec2_query(
                child_network_type
            )
        )
    return out
