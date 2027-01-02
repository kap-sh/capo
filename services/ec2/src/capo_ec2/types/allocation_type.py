"""Generated from Smithy shape ``com.amazonaws.ec2#AllocationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AllocationType: TypeAlias = Literal[
    "used",
    "future",
    "cancelling",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AllocationType:
    return cast(AllocationType, text)


def _deserialize_ec2_query(el: Element) -> AllocationType:
    return _from_ec2_query_text(el.text or "")
