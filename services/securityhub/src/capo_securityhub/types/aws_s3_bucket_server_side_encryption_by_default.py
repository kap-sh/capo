"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketServerSideEncryptionByDefault``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsS3BucketServerSideEncryptionByDefault(TypedDict, closed=True):
    sse_algorithm: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Server-side encryption algorithm to use for the default encryption. Valid values are <code>aws: kms</code> or <code>AES256</code>.</p>"""
    kms_master_key_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>KMS key ID to use for the default encryption.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsS3BucketServerSideEncryptionByDefault) -> dict:
    out: dict = {}
    if "sse_algorithm" in value:
        out["SSEAlgorithm"] = value["sse_algorithm"]
    if "kms_master_key_id" in value:
        out["KMSMasterKeyID"] = value["kms_master_key_id"]
    return out


def _deserialize_json(data: dict) -> AwsS3BucketServerSideEncryptionByDefault:
    out: AwsS3BucketServerSideEncryptionByDefault = {}  # type: ignore[typeddict-item]
    if data.get("SSEAlgorithm") is not None:
        out["sse_algorithm"] = data["SSEAlgorithm"]
    if data.get("KMSMasterKeyID") is not None:
        out["kms_master_key_id"] = data["KMSMasterKeyID"]
    return out
