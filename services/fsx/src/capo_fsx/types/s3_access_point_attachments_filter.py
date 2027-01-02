"""Generated from Smithy shape ``com.amazonaws.fsx#S3AccessPointAttachmentsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.s3_access_point_attachments_filter_name
    import capo_fsx.types.s3_access_point_attachments_filter_values


class S3AccessPointAttachmentsFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_fsx.types.s3_access_point_attachments_filter_name.S3AccessPointAttachmentsFilterName"
    ]
    """<p>The name of the filter.</p>"""
    values: NotRequired[
        "capo_fsx.types.s3_access_point_attachments_filter_values.S3AccessPointAttachmentsFilterValues"
    ]
    """<p>The values of the filter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3AccessPointAttachmentsFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_fsx.types.s3_access_point_attachments_filter_name

        out["Name"] = (
            capo_fsx.types.s3_access_point_attachments_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "values" in value:
        import capo_fsx.types.s3_access_point_attachments_filter_values

        out["Values"] = (
            capo_fsx.types.s3_access_point_attachments_filter_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out
