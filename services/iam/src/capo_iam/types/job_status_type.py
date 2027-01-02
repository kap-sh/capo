"""Generated from Smithy shape ``com.amazonaws.iam#jobStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

jobStatusType: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> jobStatusType:
    return cast(jobStatusType, text)


def _deserialize_query(el: Element) -> jobStatusType:
    return _from_query_text(el.text or "")
