"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VerifiedAccessEndpointType: TypeAlias = Literal[
    "load-balancer",
    "network-interface",
    "rds",
    "cidr",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VerifiedAccessEndpointType) -> str:
    return value


def _from_ec2_query_text(text: str) -> VerifiedAccessEndpointType:
    return cast(VerifiedAccessEndpointType, text)


def _serialize_ec2_query(
    value: VerifiedAccessEndpointType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointType:
    return _from_ec2_query_text(el.text or "")
