"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointProtocol``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VerifiedAccessEndpointProtocol: TypeAlias = Literal[
    "http",
    "https",
    "tcp",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VerifiedAccessEndpointProtocol) -> str:
    return value


def _from_ec2_query_text(text: str) -> VerifiedAccessEndpointProtocol:
    return cast(VerifiedAccessEndpointProtocol, text)


def _serialize_ec2_query(
    value: VerifiedAccessEndpointProtocol, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointProtocol:
    return _from_ec2_query_text(el.text or "")
