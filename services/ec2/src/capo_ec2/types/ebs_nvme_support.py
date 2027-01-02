"""Generated from Smithy shape ``com.amazonaws.ec2#EbsNvmeSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EbsNvmeSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
    "required",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> EbsNvmeSupport:
    return cast(EbsNvmeSupport, text)


def _deserialize_ec2_query(el: Element) -> EbsNvmeSupport:
    return _from_ec2_query_text(el.text or "")
