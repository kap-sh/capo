"""Generated from Smithy shape ``com.amazonaws.ec2#TrimState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TrimState: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TrimState:
    return cast(TrimState, text)


def _deserialize_ec2_query(el: Element) -> TrimState:
    return _from_ec2_query_text(el.text or "")
