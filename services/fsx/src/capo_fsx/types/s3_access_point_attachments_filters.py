"""Generated from Smithy shape ``com.amazonaws.fsx#S3AccessPointAttachmentsFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.s3_access_point_attachments_filter

S3AccessPointAttachmentsFilters: TypeAlias = list[
    "capo_fsx.types.s3_access_point_attachments_filter.S3AccessPointAttachmentsFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3AccessPointAttachmentsFilters) -> list:
    import capo_fsx.types.s3_access_point_attachments_filter

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.s3_access_point_attachments_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
