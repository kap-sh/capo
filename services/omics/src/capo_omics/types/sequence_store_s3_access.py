"""Generated from Smithy shape ``com.amazonaws.omics#SequenceStoreS3Access``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.access_log_location
    import capo_omics.types.s3_access_point_arn
    import capo_omics.types.s3_uri


class SequenceStoreS3Access(TypedDict, closed=True):
    s3_uri: NotRequired["capo_omics.types.s3_uri.S3Uri"]
    """<p>The S3 URI of the sequence store.</p>"""
    s3_access_point_arn: NotRequired[
        "capo_omics.types.s3_access_point_arn.S3AccessPointArn"
    ]
    """<p>This is ARN of the access point associated with the S3 bucket storing read sets.</p>"""
    access_log_location: NotRequired[
        "capo_omics.types.access_log_location.AccessLogLocation"
    ]
    """<p>Location of the access logs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SequenceStoreS3Access:
    out: SequenceStoreS3Access = {}  # type: ignore[typeddict-item]
    if data.get("s3Uri") is not None:
        out["s3_uri"] = data["s3Uri"]
    if data.get("s3AccessPointArn") is not None:
        out["s3_access_point_arn"] = data["s3AccessPointArn"]
    if data.get("accessLogLocation") is not None:
        out["access_log_location"] = data["accessLogLocation"]
    return out
