"""Generated from Smithy shape ``com.amazonaws.ec2#ActivityStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ActivityStatus: TypeAlias = Literal[
    "error",
    "pending_fulfillment",
    "pending_termination",
    "fulfilled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ActivityStatus:
    return cast(ActivityStatus, text)


def _deserialize_ec2_query(el: Element) -> ActivityStatus:
    return _from_ec2_query_text(el.text or "")
