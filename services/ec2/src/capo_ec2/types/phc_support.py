"""Generated from Smithy shape ``com.amazonaws.ec2#PhcSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PhcSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> PhcSupport:
    return cast(PhcSupport, text)


def _deserialize_ec2_query(el: Element) -> PhcSupport:
    return _from_ec2_query_text(el.text or "")
