"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2VolumeAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_volume_attachment

AwsEc2VolumeAttachmentList: TypeAlias = list[
    "capo_securityhub.types.aws_ec2_volume_attachment.AwsEc2VolumeAttachment"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2VolumeAttachmentList) -> list:
    import capo_securityhub.types.aws_ec2_volume_attachment

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ec2_volume_attachment._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsEc2VolumeAttachmentList:
    import capo_securityhub.types.aws_ec2_volume_attachment

    out: AwsEc2VolumeAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ec2_volume_attachment._deserialize_json(item)
        )
    return out
