"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceIdentifiersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_resource_identifier

ResourceIdentifiersList: TypeAlias = list[
    "capo_config_service.types.aggregate_resource_identifier.AggregateResourceIdentifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceIdentifiersList) -> list:
    import capo_config_service.types.aggregate_resource_identifier

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.aggregate_resource_identifier._serialize_aws_json_1_1(
                item
            )
        )
    return out
