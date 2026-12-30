"""Generated from Smithy shape ``com.amazonaws.elasticache#ChangeType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ChangeType: TypeAlias = Literal[
    "immediate",
    "requires-reboot",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ChangeType:
    return cast(ChangeType, text)


def deserialize_query(el: Element) -> ChangeType:
    return from_query_text(el.text or "")
