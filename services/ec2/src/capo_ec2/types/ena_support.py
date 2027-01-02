"""Generated from Smithy shape ``com.amazonaws.ec2#EnaSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EnaSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
    "required",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> EnaSupport:
    return cast(EnaSupport, text)


def _deserialize_ec2_query(el: Element) -> EnaSupport:
    return _from_ec2_query_text(el.text or "")
