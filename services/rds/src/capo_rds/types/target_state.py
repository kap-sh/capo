"""Generated from Smithy shape ``com.amazonaws.rds#TargetState``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

TargetState: TypeAlias = Literal[
    "REGISTERING",
    "AVAILABLE",
    "UNAVAILABLE",
    "UNUSED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> TargetState:
    return cast(TargetState, text)


def _deserialize_query(el: Element) -> TargetState:
    return _from_query_text(el.text or "")
