"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayAttachmentNatGatewaySupportValue``."""

from typing import Literal, TypeAlias

TransitGatewayAttachmentNatGatewaySupportValue: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: TransitGatewayAttachmentNatGatewaySupportValue) -> str:
    return value


def serialize_ec2_query(
    value: TransitGatewayAttachmentNatGatewaySupportValue,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
