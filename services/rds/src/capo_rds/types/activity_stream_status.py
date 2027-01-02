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
def _from_query_text(text: str) -> ActivityStreamStatus:
    return cast(ActivityStreamStatus, text)


def _deserialize_query(el: Element) -> ActivityStreamStatus:
    return _from_query_text(el.text or "")
