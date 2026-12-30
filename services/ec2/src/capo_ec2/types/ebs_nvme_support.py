"""Generated from Smithy shape ``com.amazonaws.ec2#EbsNvmeSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EbsNvmeSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
    "required",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> EbsNvmeSupport:
    return cast(EbsNvmeSupport, text)


def deserialize_ec2_query(el: Element) -> EbsNvmeSupport:
    return from_ec2_query_text(el.text or "")
