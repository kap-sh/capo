"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackResourceDriftStatusFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_resource_drift_status

StackResourceDriftStatusFilters: TypeAlias = list[
    "capo_cloudformation.types.stack_resource_drift_status.StackResourceDriftStatus"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: StackResourceDriftStatusFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_resource_drift_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_resource_drift_status._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: StackResourceDriftStatusFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_resource_drift_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_resource_drift_status._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
