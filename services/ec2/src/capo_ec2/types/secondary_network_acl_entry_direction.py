"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryDirection``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryNetworkAclEntryDirection: TypeAlias = Literal[
    "ingress",
    "egress",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: SecondaryNetworkAclEntryDirection) -> str:
    return value


def from_ec2_query_text(text: str) -> SecondaryNetworkAclEntryDirection:
    return cast(SecondaryNetworkAclEntryDirection, text)


def serialize_ec2_query(
    value: SecondaryNetworkAclEntryDirection, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryDirection:
    return from_ec2_query_text(el.text or "")
