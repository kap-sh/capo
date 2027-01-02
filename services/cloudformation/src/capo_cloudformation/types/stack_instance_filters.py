"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackInstanceFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_instance_filter

StackInstanceFilters: TypeAlias = list[
    "capo_cloudformation.types.stack_instance_filter.StackInstanceFilter"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: StackInstanceFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_instance_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_instance_filter._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: StackInstanceFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_instance_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_instance_filter._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
