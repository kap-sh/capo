"""Generated from Smithy shape ``com.amazonaws.fsx#S3AccessPointAttachments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.s3_access_point_attachment

S3AccessPointAttachments: TypeAlias = list[
    "capo_fsx.types.s3_access_point_attachment.S3AccessPointAttachment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> S3AccessPointAttachments:
    import capo_fsx.types.s3_access_point_attachment

    out: S3AccessPointAttachments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.s3_access_point_attachment._deserialize_aws_json_1_1(item)
        )
    return out
