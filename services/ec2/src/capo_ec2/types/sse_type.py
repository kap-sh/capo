"""Generated from Smithy shape ``com.amazonaws.ec2#SSEType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SSEType: TypeAlias = Literal[
    "sse-ebs",
    "sse-kms",
    "none",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> SSEType:
    return cast(SSEType, text)


def deserialize_ec2_query(el: Element) -> SSEType:
    return from_ec2_query_text(el.text or "")
