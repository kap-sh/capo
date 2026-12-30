"""Generated from Smithy shape ``com.amazonaws.elasticache#MultiAZStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

MultiAZStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> MultiAZStatus:
    return cast(MultiAZStatus, text)


def deserialize_query(el: Element) -> MultiAZStatus:
    return from_query_text(el.text or "")
