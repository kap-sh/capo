"""Generated from Smithy shape ``com.amazonaws.cloudformation#ScannedResourceIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.scanned_resource_identifier

ScannedResourceIdentifiers: TypeAlias = list[
    "capo_cloudformation.types.scanned_resource_identifier.ScannedResourceIdentifier"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ScannedResourceIdentifiers, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.scanned_resource_identifier

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.scanned_resource_identifier._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ScannedResourceIdentifiers, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.scanned_resource_identifier

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.scanned_resource_identifier._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
