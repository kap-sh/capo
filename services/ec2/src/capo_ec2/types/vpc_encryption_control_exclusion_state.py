"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEncryptionControlExclusionState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcEncryptionControlExclusionState: TypeAlias = Literal[
    "enabling",
    "enabled",
    "disabling",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VpcEncryptionControlExclusionState:
    return cast(VpcEncryptionControlExclusionState, text)


def _deserialize_ec2_query(el: Element) -> VpcEncryptionControlExclusionState:
    return _from_ec2_query_text(el.text or "")
