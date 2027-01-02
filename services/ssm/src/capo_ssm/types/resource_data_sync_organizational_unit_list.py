"""Generated from Smithy shape ``com.amazonaws.ssm#ResourceDataSyncOrganizationalUnitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.resource_data_sync_organizational_unit

ResourceDataSyncOrganizationalUnitList: TypeAlias = list[
    "capo_ssm.types.resource_data_sync_organizational_unit.ResourceDataSyncOrganizationalUnit"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceDataSyncOrganizationalUnitList) -> list:
    import capo_ssm.types.resource_data_sync_organizational_unit

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.resource_data_sync_organizational_unit._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ResourceDataSyncOrganizationalUnitList:
    import capo_ssm.types.resource_data_sync_organizational_unit

    out: ResourceDataSyncOrganizationalUnitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.resource_data_sync_organizational_unit._deserialize_aws_json_1_1(
                item
            )
        )
    return out
