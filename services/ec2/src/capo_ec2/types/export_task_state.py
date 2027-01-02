"""Generated from Smithy shape ``com.amazonaws.ec2#ExportTaskState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ExportTaskState: TypeAlias = Literal[
    "active",
    "cancelling",
    "cancelled",
    "completed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ExportTaskState:
    return cast(ExportTaskState, text)


def _deserialize_ec2_query(el: Element) -> ExportTaskState:
    return _from_ec2_query_text(el.text or "")
