"""Generated from Smithy shape ``com.amazonaws.ec2#PropagatingVgw``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class PropagatingVgw(TypedDict, closed=True):
    gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the virtual private gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PropagatingVgw:
    out: PropagatingVgw = {}  # type: ignore[typeddict-item]
    child_gateway_id = el.find("gatewayId")
    if child_gateway_id is not None:
        out["gateway_id"] = str(child_gateway_id.text or "")
    return out
