"""Generated from Smithy shape ``com.amazonaws.pinpoint#ImportJobResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__boolean
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.format


class ImportJobResource(TypedDict, closed=True):
    define_segment: NotRequired["capo_pinpoint.types.__boolean.__boolean"]
    """<p>Specifies whether the import job creates a segment that contains the endpoints, when the endpoint definitions are imported.</p>"""
    external_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>(Deprecated) Your AWS account ID, which you assigned to an external ID key in an IAM trust policy. Amazon Pinpoint previously used this value to assume an IAM role when importing endpoint definitions, but we removed this requirement. We don't recommend use of external IDs for IAM roles that are assumed by Amazon Pinpoint.</p>"""
    format: NotRequired["capo_pinpoint.types.format.Format"]
    """<p>The format of the files that contain the endpoint definitions to import. Valid values are: CSV, for comma-separated values format; and, JSON, for newline-delimited JSON format.</p> <p>If the files are stored in an Amazon S3 location and that location contains multiple files that use different formats, Amazon Pinpoint imports data only from the files that use the specified format.</p>"""
    register_endpoints: NotRequired["capo_pinpoint.types.__boolean.__boolean"]
    """<p>Specifies whether the import job registers the endpoints with Amazon Pinpoint, when the endpoint definitions are imported.</p>"""
    role_arn: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that authorizes Amazon Pinpoint to access the Amazon S3 location to import endpoint definitions from.</p>"""
    s3_url: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The URL of the Amazon Simple Storage Service (Amazon S3) bucket that contains the endpoint definitions to import. This location can be a folder or a single file. If the location is a folder, Amazon Pinpoint imports endpoint definitions from the files in this location, including any subfolders that the folder contains.</p> <p>The URL should be in the following format: s3://<replaceable>bucket-name</replaceable>/<replaceable>folder-name</replaceable>/<replaceable>file-name</replaceable>. The location can end with the key for an individual object or a prefix that qualifies multiple objects.</p>"""
    segment_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The identifier for the segment that the import job updates or adds endpoint definitions to, if the import job updates an existing segment.</p>"""
    segment_name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom name for the segment that's created by the import job, if the value of the DefineSegment property is true.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportJobResource:
    out: ImportJobResource = {}  # type: ignore[typeddict-item]
    if data.get("DefineSegment") is not None:
        out["define_segment"] = data["DefineSegment"]
    if data.get("ExternalId") is not None:
        out["external_id"] = data["ExternalId"]
    if data.get("Format") is not None:
        import capo_pinpoint.types.format

        out["format"] = capo_pinpoint.types.format._deserialize_json(data["Format"])
    if data.get("RegisterEndpoints") is not None:
        out["register_endpoints"] = data["RegisterEndpoints"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("S3Url") is not None:
        out["s3_url"] = data["S3Url"]
    if data.get("SegmentId") is not None:
        out["segment_id"] = data["SegmentId"]
    if data.get("SegmentName") is not None:
        out["segment_name"] = data["SegmentName"]
    return out
