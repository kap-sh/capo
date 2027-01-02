"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaGlobalSecondaryIndexSettingsDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.replica_global_secondary_index_settings_description

ReplicaGlobalSecondaryIndexSettingsDescriptionList: TypeAlias = list[
    "capo_dynamodb.types.replica_global_secondary_index_settings_description.ReplicaGlobalSecondaryIndexSettingsDescription"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> ReplicaGlobalSecondaryIndexSettingsDescriptionList:
    import capo_dynamodb.types.replica_global_secondary_index_settings_description

    out: ReplicaGlobalSecondaryIndexSettingsDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.replica_global_secondary_index_settings_description._deserialize_aws_json_1_0(
                item
            )
        )
    return out
