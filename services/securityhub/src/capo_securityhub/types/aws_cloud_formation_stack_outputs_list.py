"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCloudFormationStackOutputsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_cloud_formation_stack_outputs_details

AwsCloudFormationStackOutputsList: TypeAlias = list[
    "capo_securityhub.types.aws_cloud_formation_stack_outputs_details.AwsCloudFormationStackOutputsDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCloudFormationStackOutputsList) -> list:
    import capo_securityhub.types.aws_cloud_formation_stack_outputs_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_cloud_formation_stack_outputs_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsCloudFormationStackOutputsList:
    import capo_securityhub.types.aws_cloud_formation_stack_outputs_details

    out: AwsCloudFormationStackOutputsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_cloud_formation_stack_outputs_details._deserialize_json(
                item
            )
        )
    return out
