"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorExecutionStatusFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_refactor_execution_status

StackRefactorExecutionStatusFilter: TypeAlias = list[
    "capo_cloudformation.types.stack_refactor_execution_status.StackRefactorExecutionStatus"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: StackRefactorExecutionStatusFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_refactor_execution_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_refactor_execution_status._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: StackRefactorExecutionStatusFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_refactor_execution_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_refactor_execution_status._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
