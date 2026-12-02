"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryNetworkAclAssociationState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "update-in-progress",
    "update-complete",
    "update-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: SecondaryNetworkAclAssociationState) -> str:
    return value


def from_ec2_query_text(text: str) -> SecondaryNetworkAclAssociationState:
    return cast(SecondaryNetworkAclAssociationState, text)


def serialize_ec2_query(
    value: SecondaryNetworkAclAssociationState,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclAssociationState:
    return from_ec2_query_text(el.text or "")
