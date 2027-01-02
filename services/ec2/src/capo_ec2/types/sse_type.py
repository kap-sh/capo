"""Generated from Smithy shape ``com.amazonaws.ec2#SSEType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SSEType: TypeAlias = Literal[
    "sse-ebs",
    "sse-kms",
    "none",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SSEType:
    return cast(SSEType, text)


def _deserialize_ec2_query(el: Element) -> SSEType:
    return _from_ec2_query_text(el.text or "")
