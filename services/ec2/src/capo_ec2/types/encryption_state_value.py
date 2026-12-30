"""Generated from Smithy shape ``com.amazonaws.ec2#EncryptionStateValue``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EncryptionStateValue: TypeAlias = Literal[
    "enabling",
    "enabled",
    "disabling",
    "disabled",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> EncryptionStateValue:
    return cast(EncryptionStateValue, text)


def deserialize_ec2_query(el: Element) -> EncryptionStateValue:
    return from_ec2_query_text(el.text or "")
