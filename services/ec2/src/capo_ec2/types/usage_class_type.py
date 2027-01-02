"""Generated from Smithy shape ``com.amazonaws.ec2#UsageClassType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

UsageClassType: TypeAlias = Literal[
    "spot",
    "on-demand",
    "capacity-block",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> UsageClassType:
    return cast(UsageClassType, text)


def _deserialize_ec2_query(el: Element) -> UsageClassType:
    return _from_ec2_query_text(el.text or "")
