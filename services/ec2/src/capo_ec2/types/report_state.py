"""Generated from Smithy shape ``com.amazonaws.ec2#ReportState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReportState: TypeAlias = Literal[
    "running",
    "cancelled",
    "complete",
    "error",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ReportState:
    return cast(ReportState, text)


def _deserialize_ec2_query(el: Element) -> ReportState:
    return _from_ec2_query_text(el.text or "")
