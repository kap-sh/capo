"""Generated from Smithy shape ``com.amazonaws.neptune#FailoverStatus``."""

from typing import Literal, TypeAlias, cast

from capo_neptune._protocol.xml import Element

FailoverStatus: TypeAlias = Literal[
    "pending",
    "failing-over",
    "cancelling",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> FailoverStatus:
    return cast(FailoverStatus, text)


def deserialize_query(el: Element) -> FailoverStatus:
    return from_query_text(el.text or "")
