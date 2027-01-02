"""Generated from Smithy shape ``com.amazonaws.lightsail#GetBucketAccessKeysRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.bucket_name


class GetBucketAccessKeysRequest(TypedDict, closed=True):
    bucket_name: "capo_lightsail.types.bucket_name.BucketName"
    """<p>The name of the bucket for which to return access keys.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetBucketAccessKeysRequest) -> dict:
    out: dict = {}
    out["bucketName"] = value["bucket_name"]
    return out
