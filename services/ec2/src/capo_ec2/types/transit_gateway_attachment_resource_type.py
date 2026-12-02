"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayAttachmentResourceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayAttachmentResourceType: TypeAlias = Literal[
    "vpc",
    "vpn",
    "vpn-concentrator",
    "direct-connect-gateway",
    "connect",
    "peering",
    "tgw-peering",
    "network-function",
    "client-vpn",
    "sse-connect",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: TransitGatewayAttachmentResourceType) -> str:
    return value


def from_ec2_query_text(text: str) -> TransitGatewayAttachmentResourceType:
    return cast(TransitGatewayAttachmentResourceType, text)


def serialize_ec2_query(
    value: TransitGatewayAttachmentResourceType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> TransitGatewayAttachmentResourceType:
    return from_ec2_query_text(el.text or "")
