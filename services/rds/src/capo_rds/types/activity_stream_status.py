"""Generated from Smithy shape ``com.amazonaws.rds#ActivityStreamStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

ActivityStreamStatus: TypeAlias = Literal[
    "stopped",
    "starting",
    "started",
    "stopping",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ActivityStreamStatus:
    return cast(ActivityStreamStatus, text)


def deserialize_query(el: Element) -> ActivityStreamStatus:
    return from_query_text(el.text or "")
