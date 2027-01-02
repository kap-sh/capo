"""Generated from Smithy shape ``com.amazonaws.ec2#CreateTransitGatewayConnectRequestOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.protocol_value


class CreateTransitGatewayConnectRequestOptions(TypedDict, closed=True):
    protocol: NotRequired["capo_ec2.types.protocol_value.ProtocolValue"]
    """<p>The tunnel protocol.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateTransitGatewayConnectRequestOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "protocol" in value:
        import capo_ec2.types.protocol_value

        capo_ec2.types.protocol_value._serialize_ec2_query(
            value["protocol"], pairs, f"{key_prefix}Protocol"
        )
