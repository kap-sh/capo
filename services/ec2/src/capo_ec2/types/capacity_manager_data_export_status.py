"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityManagerDataExportStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityManagerDataExportStatus: TypeAlias = Literal[
    "pending",
    "in-progress",
    "delivered",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> CapacityManagerDataExportStatus:
    return cast(CapacityManagerDataExportStatus, text)


def deserialize_ec2_query(el: Element) -> CapacityManagerDataExportStatus:
    return from_ec2_query_text(el.text or "")
