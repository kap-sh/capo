"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryAction``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryNetworkAclEntryAction: TypeAlias = Literal[
    "allow",
    "deny",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: SecondaryNetworkAclEntryAction) -> str:
    return value


def from_ec2_query_text(text: str) -> SecondaryNetworkAclEntryAction:
    return cast(SecondaryNetworkAclEntryAction, text)


def serialize_ec2_query(
    value: SecondaryNetworkAclEntryAction, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryAction:
    return from_ec2_query_text(el.text or "")
