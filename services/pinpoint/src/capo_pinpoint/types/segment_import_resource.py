"""Generated from Smithy shape ``com.amazonaws.pinpoint#SegmentImportResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.format
    import capo_pinpoint.types.map_of__integer


class SegmentImportResource(TypedDict, closed=True):
    channel_counts: NotRequired["capo_pinpoint.types.map_of__integer.MapOf__integer"]
    """<p>The number of channel types in the endpoint definitions that were imported to create the segment.</p>"""
    external_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>(Deprecated) Your AWS account ID, which you assigned to an external ID key in an IAM trust policy. Amazon Pinpoint previously used this value to assume an IAM role when importing endpoint definitions, but we removed this requirement. We don't recommend use of external IDs for IAM roles that are assumed by Amazon Pinpoint.</p>"""
    format: NotRequired["capo_pinpoint.types.format.Format"]
    """<p>The format of the files that were imported to create the segment. Valid values are: CSV, for comma-separated values format; and, JSON, for newline-delimited JSON format.</p>"""
    role_arn: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that authorized Amazon Pinpoint to access the Amazon S3 location to import endpoint definitions from.</p>"""
    s3_url: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The URL of the Amazon Simple Storage Service (Amazon S3) bucket that the endpoint definitions were imported from to create the segment.</p>"""
    size: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The number of endpoint definitions that were imported successfully to create the segment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SegmentImportResource:
    out: SegmentImportResource = {}  # type: ignore[typeddict-item]
    if data.get("ChannelCounts") is not None:
        import capo_pinpoint.types.map_of__integer

        out["channel_counts"] = capo_pinpoint.types.map_of__integer._deserialize_json(
            data["ChannelCounts"]
        )
    if data.get("ExternalId") is not None:
        out["external_id"] = data["ExternalId"]
    if data.get("Format") is not None:
        import capo_pinpoint.types.format

        out["format"] = capo_pinpoint.types.format._deserialize_json(data["Format"])
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("S3Url") is not None:
        out["s3_url"] = data["S3Url"]
    if data.get("Size") is not None:
        out["size"] = data["Size"]
    return out
