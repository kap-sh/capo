"""Generated from Smithy shape ``com.amazonaws.ec2#FailoverReadiness``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FailoverReadiness: TypeAlias = Literal[
    "ready",
    "not-ready",
    "insufficient-data",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FailoverReadiness:
    return cast(FailoverReadiness, text)


def _deserialize_ec2_query(el: Element) -> FailoverReadiness:
    return _from_ec2_query_text(el.text or "")
