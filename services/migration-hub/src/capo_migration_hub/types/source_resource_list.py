"""Generated from Smithy shape ``com.amazonaws.migrationhub#SourceResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.source_resource

SourceResourceList: TypeAlias = list[
    "capo_migration_hub.types.source_resource.SourceResource"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SourceResourceList:
    import capo_migration_hub.types.source_resource

    out: SourceResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub.types.source_resource._deserialize_aws_json_1_1(item)
        )
    return out
