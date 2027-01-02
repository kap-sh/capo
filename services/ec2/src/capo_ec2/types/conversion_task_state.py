"""Generated from Smithy shape ``com.amazonaws.ec2#ConversionTaskState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ConversionTaskState: TypeAlias = Literal[
    "active",
    "cancelling",
    "cancelled",
    "completed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ConversionTaskState:
    return cast(ConversionTaskState, text)


def _deserialize_ec2_query(el: Element) -> ConversionTaskState:
    return _from_ec2_query_text(el.text or "")
