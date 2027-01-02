"""Generated from Smithy shape ``com.amazonaws.elasticache#ChangeType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ChangeType: TypeAlias = Literal[
    "immediate",
    "requires-reboot",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ChangeType:
    return cast(ChangeType, text)


def _deserialize_query(el: Element) -> ChangeType:
    return _from_query_text(el.text or "")
