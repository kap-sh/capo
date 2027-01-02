"""Generated from Smithy shape ``com.amazonaws.cloudformation#ExecutionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ExecutionStatus: TypeAlias = Literal[
    "UNAVAILABLE",
    "AVAILABLE",
    "EXECUTE_IN_PROGRESS",
    "EXECUTE_COMPLETE",
    "EXECUTE_FAILED",
    "OBSOLETE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ExecutionStatus:
    return cast(ExecutionStatus, text)


def _deserialize_query(el: Element) -> ExecutionStatus:
    return _from_query_text(el.text or "")
