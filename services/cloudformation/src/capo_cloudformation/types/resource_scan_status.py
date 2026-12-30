"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceScanStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ResourceScanStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "FAILED",
    "COMPLETE",
    "EXPIRED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ResourceScanStatus:
    return cast(ResourceScanStatus, text)


def deserialize_query(el: Element) -> ResourceScanStatus:
    return from_query_text(el.text or "")
