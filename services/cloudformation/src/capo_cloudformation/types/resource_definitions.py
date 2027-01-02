"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_definition

ResourceDefinitions: TypeAlias = list[
    "capo_cloudformation.types.resource_definition.ResourceDefinition"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourceDefinitions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.resource_definition

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.resource_definition._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ResourceDefinitions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.resource_definition

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.resource_definition._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
