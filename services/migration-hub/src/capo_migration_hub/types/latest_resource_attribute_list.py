"""Generated from Smithy shape ``com.amazonaws.migrationhub#LatestResourceAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.resource_attribute

LatestResourceAttributeList: TypeAlias = list[
    "capo_migration_hub.types.resource_attribute.ResourceAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LatestResourceAttributeList:
    import capo_migration_hub.types.resource_attribute

    out: LatestResourceAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub.types.resource_attribute._deserialize_aws_json_1_1(item)
        )
    return out
