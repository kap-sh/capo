"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetKMSEncryptionKeyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.kms_key


class GetKMSEncryptionKeyResult(TypedDict, closed=True):
    kms_key: NotRequired["capo_frauddetector.types.kms_key.KMSKey"]
    """<p>The KMS encryption key.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetKMSEncryptionKeyResult:
    out: GetKMSEncryptionKeyResult = {}  # type: ignore[typeddict-item]
    if data.get("kmsKey") is not None:
        import capo_frauddetector.types.kms_key

        out["kms_key"] = capo_frauddetector.types.kms_key._deserialize_aws_json_1_1(
            data["kmsKey"]
        )
    return out
