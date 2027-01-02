"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#PutEncryptionConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.encryption_type


class PutEncryptionConfigurationRequest(TypedDict, closed=True):
    kms_key_id: NotRequired["str"]
    """<p>The ID of the KMS key that is used for encryption.</p>"""
    encryption_type: "capo_iotfleetwise.types.encryption_type.EncryptionType"
    """<p>The type of encryption. Choose <code>KMS_BASED_ENCRYPTION</code> to use a KMS key or <code>FLEETWISE_DEFAULT_ENCRYPTION</code> to use an Amazon Web Services managed key.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PutEncryptionConfigurationRequest) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    import capo_iotfleetwise.types.encryption_type

    out["encryptionType"] = (
        capo_iotfleetwise.types.encryption_type._serialize_aws_json_1_0(
            value["encryption_type"]
        )
    )
    return out
