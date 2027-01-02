"""Generated from Smithy shape ``com.amazonaws.shield#AssociateDRTLogBucketRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_shield.types.log_bucket


class AssociateDRTLogBucketRequest(TypedDict, closed=True):
    log_bucket: "capo_shield.types.log_bucket.LogBucket"
    """<p>The Amazon S3 bucket that contains the logs that you want to share.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateDRTLogBucketRequest) -> dict:
    out: dict = {}
    out["LogBucket"] = value["log_bucket"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateDRTLogBucketRequest) -> dict:
    out: dict = {}
    out["LogBucket"] = value["log_bucket"]
    return out
