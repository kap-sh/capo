"""Generated from Smithy shape ``com.amazonaws.pinpoint#ExportJobResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string


class ExportJobResource(TypedDict, closed=True):
    role_arn: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that authorized Amazon Pinpoint to access the Amazon S3 location where the endpoint definitions were exported to.</p>"""
    s3_url_prefix: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The URL of the location in an Amazon Simple Storage Service (Amazon S3) bucket where the endpoint definitions were exported to. This location is typically a folder that contains multiple files. The URL should be in the following format: s3://<replaceable>bucket-name</replaceable>/<replaceable>folder-name</replaceable>/.</p>"""
    segment_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The identifier for the segment that the endpoint definitions were exported from. If this value isn't present, Amazon Pinpoint exported definitions for all the endpoints that are associated with the application.</p>"""
    segment_version: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The version of the segment that the endpoint definitions were exported from.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportJobResource:
    out: ExportJobResource = {}  # type: ignore[typeddict-item]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("S3UrlPrefix") is not None:
        out["s3_url_prefix"] = data["S3UrlPrefix"]
    if data.get("SegmentId") is not None:
        out["segment_id"] = data["SegmentId"]
    if data.get("SegmentVersion") is not None:
        out["segment_version"] = data["SegmentVersion"]
    return out
