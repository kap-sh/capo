"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryInterfaceVlanMode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryInterfaceVlanMode: TypeAlias = Literal["access",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: SecondaryInterfaceVlanMode) -> str:
    return value


def from_ec2_query_text(text: str) -> SecondaryInterfaceVlanMode:
    return cast(SecondaryInterfaceVlanMode, text)


def serialize_ec2_query(
    value: SecondaryInterfaceVlanMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> SecondaryInterfaceVlanMode:
    return from_ec2_query_text(el.text or "")
