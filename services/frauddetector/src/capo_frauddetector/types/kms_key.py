"""Generated from Smithy shape ``com.amazonaws.frauddetector#KMSKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.kms_encryption_key_arn


class KMSKey(TypedDict, closed=True):
    kms_encryption_key_arn: NotRequired[
        "capo_frauddetector.types.kms_encryption_key_arn.KmsEncryptionKeyArn"
    ]
    """<p>The encryption key ARN.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> KMSKey:
    out: KMSKey = {}  # type: ignore[typeddict-item]
    if data.get("kmsEncryptionKeyArn") is not None:
        out["kms_encryption_key_arn"] = data["kmsEncryptionKeyArn"]
    return out
