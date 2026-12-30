"""Generated from Smithy shape ``com.amazonaws.ec2#EphemeralNvmeSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EphemeralNvmeSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
    "required",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> EphemeralNvmeSupport:
    return cast(EphemeralNvmeSupport, text)


def deserialize_ec2_query(el: Element) -> EphemeralNvmeSupport:
    return from_ec2_query_text(el.text or "")
