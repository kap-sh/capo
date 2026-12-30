"""Generated from Smithy shape ``com.amazonaws.sns#NumberCapability``."""

from typing import Literal, TypeAlias, cast

from capo_sns._protocol.xml import Element

"""Enum listing out all supported number capabilities."""
NumberCapability: TypeAlias = Literal[
    "SMS",
    "MMS",
    "VOICE",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> NumberCapability:
    return cast(NumberCapability, text)


def deserialize_query(el: Element) -> NumberCapability:
    return from_query_text(el.text or "")
