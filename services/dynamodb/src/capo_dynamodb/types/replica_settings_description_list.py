"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaSettingsDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.replica_settings_description

ReplicaSettingsDescriptionList: TypeAlias = list[
    "capo_dynamodb.types.replica_settings_description.ReplicaSettingsDescription"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ReplicaSettingsDescriptionList:
    import capo_dynamodb.types.replica_settings_description

    out: ReplicaSettingsDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.replica_settings_description._deserialize_aws_json_1_0(
                item
            )
        )
    return out
