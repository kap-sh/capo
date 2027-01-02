"""Generated from Smithy shape ``com.amazonaws.cloudformation#BatchDescribeTypeConfigurationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.type_configuration_identifiers


class BatchDescribeTypeConfigurationsInput(TypedDict, closed=True):
    type_configuration_identifiers: NotRequired[
        "capo_cloudformation.types.type_configuration_identifiers.TypeConfigurationIdentifiers"
    ]
    """<p>The list of identifiers for the desired extension configurations.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: BatchDescribeTypeConfigurationsInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type_configuration_identifiers" in value:
        import capo_cloudformation.types.type_configuration_identifiers

        capo_cloudformation.types.type_configuration_identifiers._serialize_query(
            value["type_configuration_identifiers"],
            pairs,
            f"{key_prefix}TypeConfigurationIdentifiers",
        )
