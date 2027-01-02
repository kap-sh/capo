"""Generated from Smithy shape ``com.amazonaws.iam#ResourceNameListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam.types.resource_name_type

ResourceNameListType: TypeAlias = list[
    "capo_iam.types.resource_name_type.ResourceNameType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourceNameListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ResourceNameListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
