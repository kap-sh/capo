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
def to_query_text(value: BranchStatus) -> str:
    return value


def from_query_text(text: str) -> BranchStatus:
    return cast(BranchStatus, text)


def serialize_query(
    value: BranchStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> BranchStatus:
    return from_query_text(el.text or "")
