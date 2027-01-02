"""Generated from Smithy shape ``com.amazonaws.ssoadmin#InstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.instance_metadata

InstanceList: TypeAlias = list[
    "capo_sso_admin.types.instance_metadata.InstanceMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceList:
    import capo_sso_admin.types.instance_metadata

    out: InstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.instance_metadata._deserialize_aws_json_1_1(item)
        )
    return out
