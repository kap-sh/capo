"""Generated from Smithy shape ``com.amazonaws.ssm#ResourceDataSyncItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.resource_data_sync_item

ResourceDataSyncItemList: TypeAlias = list[
    "capo_ssm.types.resource_data_sync_item.ResourceDataSyncItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceDataSyncItemList:
    import capo_ssm.types.resource_data_sync_item

    out: ResourceDataSyncItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.resource_data_sync_item._deserialize_aws_json_1_1(item)
        )
    return out
