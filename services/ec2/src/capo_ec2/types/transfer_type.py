"""Generated from Smithy shape ``com.amazonaws.ec2#TransferType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransferType: TypeAlias = Literal[
    "time-based",
    "standard",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransferType:
    return cast(TransferType, text)


def _deserialize_ec2_query(el: Element) -> TransferType:
    return _from_ec2_query_text(el.text or "")
