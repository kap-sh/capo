"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceAssociationStatusInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_association_status_info

InstanceAssociationStatusInfos: TypeAlias = list[
    "capo_ssm.types.instance_association_status_info.InstanceAssociationStatusInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceAssociationStatusInfos:
    import capo_ssm.types.instance_association_status_info

    out: InstanceAssociationStatusInfos = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.instance_association_status_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
