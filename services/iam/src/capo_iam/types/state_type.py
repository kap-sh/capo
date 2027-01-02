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
def _from_query_text(text: str) -> stateType:
    return cast(stateType, text)


def _deserialize_query(el: Element) -> stateType:
    return _from_query_text(el.text or "")
