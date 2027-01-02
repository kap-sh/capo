"""Generated from Smithy shape ``com.amazonaws.lightsail#CloudFormationStackRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.cloud_formation_stack_record

CloudFormationStackRecordList: TypeAlias = list[
    "capo_lightsail.types.cloud_formation_stack_record.CloudFormationStackRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CloudFormationStackRecordList:
    import capo_lightsail.types.cloud_formation_stack_record

    out: CloudFormationStackRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.cloud_formation_stack_record._deserialize_aws_json_1_1(
                item
            )
        )
    return out
