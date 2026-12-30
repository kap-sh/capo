"""Generated from Smithy shape ``com.amazonaws.iam#stateType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

stateType: TypeAlias = Literal[
    "UNASSIGNED",
    "ASSIGNED",
    "PENDING_APPROVAL",
    "FINALIZED",
    "ACCEPTED",
    "REJECTED",
    "EXPIRED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> stateType:
    return cast(stateType, text)


def deserialize_query(el: Element) -> stateType:
    return from_query_text(el.text or "")
