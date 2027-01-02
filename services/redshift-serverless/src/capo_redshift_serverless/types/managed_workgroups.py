"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ManagedWorkgroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.managed_workgroup_list_item

ManagedWorkgroups: TypeAlias = list[
    "capo_redshift_serverless.types.managed_workgroup_list_item.ManagedWorkgroupListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedWorkgroups:
    import capo_redshift_serverless.types.managed_workgroup_list_item

    out: ManagedWorkgroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.managed_workgroup_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
