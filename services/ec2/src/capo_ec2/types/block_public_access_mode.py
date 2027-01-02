"""Generated from Smithy shape ``com.amazonaws.ec2#BlockPublicAccessMode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

BlockPublicAccessMode: TypeAlias = Literal[
    "off",
    "block-bidirectional",
    "block-ingress",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> BlockPublicAccessMode:
    return cast(BlockPublicAccessMode, text)


def _deserialize_ec2_query(el: Element) -> BlockPublicAccessMode:
    return _from_ec2_query_text(el.text or "")
