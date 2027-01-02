"""Generated from Smithy shape ``com.amazonaws.ec2#VpcBlockPublicAccessExclusionsAllowed``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcBlockPublicAccessExclusionsAllowed: TypeAlias = Literal[
    "allowed",
    "not-allowed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VpcBlockPublicAccessExclusionsAllowed:
    return cast(VpcBlockPublicAccessExclusionsAllowed, text)


def _deserialize_ec2_query(el: Element) -> VpcBlockPublicAccessExclusionsAllowed:
    return _from_ec2_query_text(el.text or "")
