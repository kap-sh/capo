"""Generated from Smithy shape ``com.amazonaws.ec2#FlowLogsResourceType``."""

from typing import Literal, TypeAlias

FlowLogsResourceType: TypeAlias = Literal[
    "VPC",
    "Subnet",
    "NetworkInterface",
    "TransitGateway",
    "TransitGatewayAttachment",
    "RegionalNatGateway",
    "CoreNetwork",
    "CoreNetworkEdge",
    "CoreNetworkAttachment",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FlowLogsResourceType) -> str:
    return value


def _serialize_ec2_query(
    value: FlowLogsResourceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
