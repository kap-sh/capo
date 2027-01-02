"""Generated from Smithy shape ``com.amazonaws.ec2#ImageState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ImageState: TypeAlias = Literal[
    "pending",
    "available",
    "invalid",
    "deregistered",
    "transient",
    "failed",
    "error",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ImageState:
    return cast(ImageState, text)


def _deserialize_ec2_query(el: Element) -> ImageState:
    return _from_ec2_query_text(el.text or "")
