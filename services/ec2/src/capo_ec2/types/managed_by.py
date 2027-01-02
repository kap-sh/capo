"""Generated from Smithy shape ``com.amazonaws.ec2#ManagedBy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ManagedBy: TypeAlias = Literal[
    "account",
    "declarative-policy",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ManagedBy:
    return cast(ManagedBy, text)


def _deserialize_ec2_query(el: Element) -> ManagedBy:
    return _from_ec2_query_text(el.text or "")
