"""Generated from Smithy shape ``com.amazonaws.fsx#S3AccessPointAttachmentsFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.s3_access_point_attachments_filter_value

S3AccessPointAttachmentsFilterValues: TypeAlias = list[
    "capo_fsx.types.s3_access_point_attachments_filter_value.S3AccessPointAttachmentsFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3AccessPointAttachmentsFilterValues) -> list:
    return list(value)
