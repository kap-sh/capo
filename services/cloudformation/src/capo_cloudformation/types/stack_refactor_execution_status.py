"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorExecutionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackRefactorExecutionStatus: TypeAlias = Literal[
    "UNAVAILABLE",
    "AVAILABLE",
    "OBSOLETE",
    "EXECUTE_IN_PROGRESS",
    "EXECUTE_COMPLETE",
    "EXECUTE_FAILED",
    "ROLLBACK_IN_PROGRESS",
    "ROLLBACK_COMPLETE",
    "ROLLBACK_FAILED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: StackRefactorExecutionStatus) -> str:
    return value


def _from_query_text(text: str) -> StackRefactorExecutionStatus:
    return cast(StackRefactorExecutionStatus, text)


def _serialize_query(
    value: StackRefactorExecutionStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> StackRefactorExecutionStatus:
    return _from_query_text(el.text or "")
