"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_mapping

ResourceMappings: TypeAlias = list[
    "capo_cloudformation.types.resource_mapping.ResourceMapping"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourceMappings, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.resource_mapping

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.resource_mapping._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ResourceMappings, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.resource_mapping

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.resource_mapping._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
