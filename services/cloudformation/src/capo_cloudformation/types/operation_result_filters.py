"""Generated from Smithy shape ``com.amazonaws.cloudformation#OperationResultFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.operation_result_filter

OperationResultFilters: TypeAlias = list[
    "capo_cloudformation.types.operation_result_filter.OperationResultFilter"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: OperationResultFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.operation_result_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.operation_result_filter._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: OperationResultFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.operation_result_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.operation_result_filter._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
