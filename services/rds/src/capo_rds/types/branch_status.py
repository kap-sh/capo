"""Generated from Smithy shape ``com.amazonaws.rds#BranchStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

BranchStatus: TypeAlias = Literal[
    "creating",
    "available",
    "deleting",
    "failed",
    "insufficient-capacity",
    "incompatible-network",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> BranchStatus:
    return cast(BranchStatus, text)


def deserialize_query(el: Element) -> BranchStatus:
    return from_query_text(el.text or "")
