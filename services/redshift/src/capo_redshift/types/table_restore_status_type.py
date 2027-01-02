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
def _from_query_text(text: str) -> TableRestoreStatusType:
    return cast(TableRestoreStatusType, text)


def _deserialize_query(el: Element) -> TableRestoreStatusType:
    return _from_query_text(el.text or "")
