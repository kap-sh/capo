"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.resource_identifier

ResourceIdentifierList: TypeAlias = list[
    "capo_config_service.types.resource_identifier.ResourceIdentifier"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceIdentifierList:
    import capo_config_service.types.resource_identifier

    out: ResourceIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.resource_identifier._deserialize_aws_json_1_1(
                item
            )
        )
    return out
