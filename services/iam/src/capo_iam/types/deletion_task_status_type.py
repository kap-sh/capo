"""Generated from Smithy shape ``com.amazonaws.iam#DeletionTaskStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

DeletionTaskStatusType: TypeAlias = Literal[
    "SUCCEEDED",
    "IN_PROGRESS",
    "FAILED",
    "NOT_STARTED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> DeletionTaskStatusType:
    return cast(DeletionTaskStatusType, text)


def _deserialize_query(el: Element) -> DeletionTaskStatusType:
    return _from_query_text(el.text or "")
