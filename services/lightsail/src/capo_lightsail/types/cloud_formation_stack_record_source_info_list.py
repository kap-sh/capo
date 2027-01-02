"""Generated from Smithy shape ``com.amazonaws.lightsail#CloudFormationStackRecordSourceInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.cloud_formation_stack_record_source_info

CloudFormationStackRecordSourceInfoList: TypeAlias = list[
    "capo_lightsail.types.cloud_formation_stack_record_source_info.CloudFormationStackRecordSourceInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CloudFormationStackRecordSourceInfoList:
    import capo_lightsail.types.cloud_formation_stack_record_source_info

    out: CloudFormationStackRecordSourceInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.cloud_formation_stack_record_source_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
