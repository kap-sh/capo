"""Generated from Smithy shape ``com.amazonaws.ec2#AccountVpcEncryptionControlState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AccountVpcEncryptionControlState: TypeAlias = Literal[
    "default-state",
    "transitions-in-progress",
    "transitions-partially-successful",
    "transitions-successful",
    "transitions-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AccountVpcEncryptionControlState:
    return cast(AccountVpcEncryptionControlState, text)


def _deserialize_ec2_query(el: Element) -> AccountVpcEncryptionControlState:
    return _from_ec2_query_text(el.text or "")
