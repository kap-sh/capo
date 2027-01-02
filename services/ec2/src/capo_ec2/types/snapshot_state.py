"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SnapshotState: TypeAlias = Literal[
    "pending",
    "completed",
    "error",
    "recoverable",
    "recovering",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SnapshotState:
    return cast(SnapshotState, text)


def _deserialize_ec2_query(el: Element) -> SnapshotState:
    return _from_ec2_query_text(el.text or "")
