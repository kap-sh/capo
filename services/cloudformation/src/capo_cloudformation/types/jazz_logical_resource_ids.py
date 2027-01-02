"""Generated from Smithy shape ``com.amazonaws.cloudformation#JazzLogicalResourceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.logical_resource_id

JazzLogicalResourceIds: TypeAlias = list[
    "capo_cloudformation.types.logical_resource_id.LogicalResourceId"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: JazzLogicalResourceIds, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: JazzLogicalResourceIds, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
