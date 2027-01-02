"""Generated from Smithy shape ``com.amazonaws.ec2#EbsOptimizedSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EbsOptimizedSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
    "default",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> EbsOptimizedSupport:
    return cast(EbsOptimizedSupport, text)


def _deserialize_ec2_query(el: Element) -> EbsOptimizedSupport:
    return _from_ec2_query_text(el.text or "")
