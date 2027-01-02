"""Generated from Smithy shape ``com.amazonaws.migrationhub#ResourceAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.resource_attribute

ResourceAttributeList: TypeAlias = list[
    "capo_migration_hub.types.resource_attribute.ResourceAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceAttributeList) -> list:
    import capo_migration_hub.types.resource_attribute

    out: list = []
    for item in value:
        out.append(
            capo_migration_hub.types.resource_attribute._serialize_aws_json_1_1(item)
        )
    return out
