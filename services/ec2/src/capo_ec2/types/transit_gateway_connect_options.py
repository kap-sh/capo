"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayConnectOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.protocol_value


class TransitGatewayConnectOptions(TypedDict, closed=True):
    protocol: NotRequired["capo_ec2.types.protocol_value.ProtocolValue"]
    """<p>The tunnel protocol.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayConnectOptions:
    out: TransitGatewayConnectOptions = {}  # type: ignore[typeddict-item]
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        import capo_ec2.types.protocol_value

        out["protocol"] = capo_ec2.types.protocol_value._deserialize_ec2_query(
            child_protocol
        )
    return out
