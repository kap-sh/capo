"""Generated from Smithy shape ``com.amazonaws.cloudformation#TypeConfigurationIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.type_configuration_identifier

TypeConfigurationIdentifiers: TypeAlias = list[
    "capo_cloudformation.types.type_configuration_identifier.TypeConfigurationIdentifier"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TypeConfigurationIdentifiers, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.type_configuration_identifier

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.type_configuration_identifier._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: TypeConfigurationIdentifiers, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.type_configuration_identifier

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.type_configuration_identifier._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
