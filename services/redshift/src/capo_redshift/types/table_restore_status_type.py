"""Generated from Smithy shape ``com.amazonaws.redshift#TableRestoreStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

TableRestoreStatusType: TypeAlias = Literal[
    "PENDING",
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
    "CANCELED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> TableRestoreStatusType:
    return cast(TableRestoreStatusType, text)


def deserialize_query(el: Element) -> TableRestoreStatusType:
    return from_query_text(el.text or "")
