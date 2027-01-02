"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourcesToImport``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_to_import

ResourcesToImport: TypeAlias = list[
    "capo_cloudformation.types.resource_to_import.ResourceToImport"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourcesToImport, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.resource_to_import

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.resource_to_import._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ResourcesToImport, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.resource_to_import

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.resource_to_import._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
