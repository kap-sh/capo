"""Generated from Smithy shape ``com.amazonaws.s3#Encryption``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.kms_context
    import capo_s3.types.server_side_encryption
    import capo_s3.types.ssekms_key_id


class Encryption(TypedDict, closed=True):
    encryption_type: "capo_s3.types.server_side_encryption.ServerSideEncryption"
    """<p>The server-side encryption algorithm used when storing job results in Amazon S3 (for example, AES256, <code>aws:kms</code>).</p>"""
    kms_key_id: NotRequired["capo_s3.types.ssekms_key_id.SSEKMSKeyId"]
    """<p>If the encryption type is <code>aws:kms</code>, this optional value specifies the ID of the symmetric encryption customer managed key to use for encryption of job results. Amazon S3 only supports symmetric encryption KMS keys. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html">Asymmetric keys in KMS</a> in the <i>Amazon Web Services Key Management Service Developer Guide</i>.</p>"""
    kms_context: NotRequired["capo_s3.types.kms_context.KMSContext"]
    """<p>If the encryption type is <code>aws:kms</code>, this optional value can be used to specify the encryption context for the restore results.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: Encryption, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.server_side_encryption

    capo_s3.types.server_side_encryption._serialize_xml(
        value["encryption_type"], el, "EncryptionType"
    )
    if "kms_key_id" in value:
        SubElement(el, "KMSKeyId").text = str(value["kms_key_id"])
    if "kms_context" in value:
        SubElement(el, "KMSContext").text = str(value["kms_context"])


def _redact_sensitive(value: Encryption) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "kms_key_id" in value:
        out["kms_key_id"] = "*** Sensitive Data Redacted ***"
    return out
