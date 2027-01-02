"""Generated from Smithy shape ``com.amazonaws.kms#RecipientInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kms.types.attestation_document_type
    import capo_kms.types.key_encryption_mechanism


class RecipientInfo(TypedDict, closed=True):
    key_encryption_algorithm: NotRequired[
        "capo_kms.types.key_encryption_mechanism.KeyEncryptionMechanism"
    ]
    """<p>The encryption algorithm that KMS should use with the public key for an Amazon Web Services Nitro Enclave or NitroTPM to encrypt plaintext values for the response. The only valid value is <code>RSAES_OAEP_SHA_256</code>.</p>"""
    attestation_document: NotRequired[
        "capo_kms.types.attestation_document_type.AttestationDocumentType"
    ]
    """<p>The attestation document for an Amazon Web Services Nitro Enclave or a NitroTPM. This document includes the enclave's public key.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecipientInfo) -> dict:
    out: dict = {}
    if "key_encryption_algorithm" in value:
        import capo_kms.types.key_encryption_mechanism

        out["KeyEncryptionAlgorithm"] = (
            capo_kms.types.key_encryption_mechanism._serialize_aws_json_1_1(
                value["key_encryption_algorithm"]
            )
        )
    if "attestation_document" in value:
        import capo_kms.types.attestation_document_type

        out["AttestationDocument"] = (
            capo_kms.types.attestation_document_type._serialize_aws_json_1_1(
                value["attestation_document"]
            )
        )
    return out
