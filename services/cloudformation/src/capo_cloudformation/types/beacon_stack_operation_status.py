"""Generated from Smithy shape ``com.amazonaws.cloudformation#BeaconStackOperationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

BeaconStackOperationStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> BeaconStackOperationStatus:
    return cast(BeaconStackOperationStatus, text)


def _deserialize_query(el: Element) -> BeaconStackOperationStatus:
    return _from_query_text(el.text or "")
