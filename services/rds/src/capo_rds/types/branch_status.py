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
def _from_query_text(text: str) -> BranchStatus:
    return cast(BranchStatus, text)


def _deserialize_query(el: Element) -> BranchStatus:
    return _from_query_text(el.text or "")
