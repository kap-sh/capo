"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEndpointType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcEndpointType: TypeAlias = Literal[
    "Interface",
    "Gateway",
    "GatewayLoadBalancer",
    "Resource",
    "ServiceNetwork",
    "Tunnel",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VpcEndpointType) -> str:
    return value


def _from_ec2_query_text(text: str) -> VpcEndpointType:
    return cast(VpcEndpointType, text)


def _serialize_ec2_query(
    value: VpcEndpointType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> VpcEndpointType:
    return _from_ec2_query_text(el.text or "")
