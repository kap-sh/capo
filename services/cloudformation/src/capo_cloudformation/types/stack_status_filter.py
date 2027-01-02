"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackStatusFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_status

StackStatusFilter: TypeAlias = list[
    "capo_cloudformation.types.stack_status.StackStatus"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: StackStatusFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_status._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: StackStatusFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_status._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
