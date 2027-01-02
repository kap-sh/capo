"""Generated from Smithy shape ``com.amazonaws.s3#MetadataTableEncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.kms_key_arn
    import capo_s3.types.table_sse_algorithm


class MetadataTableEncryptionConfiguration(TypedDict, closed=True):
    sse_algorithm: "capo_s3.types.table_sse_algorithm.TableSseAlgorithm"
    """<p> The encryption type specified for a metadata table. To specify server-side encryption with Key Management Service (KMS) keys (SSE-KMS), use the <code>aws:kms</code> value. To specify server-side encryption with Amazon S3 managed keys (SSE-S3), use the <code>AES256</code> value. </p>"""
    kms_key_arn: NotRequired["capo_s3.types.kms_key_arn.KmsKeyArn"]
    """<p> If server-side encryption with Key Management Service (KMS) keys (SSE-KMS) is specified, you must also specify the KMS key Amazon Resource Name (ARN). You must specify a customer-managed KMS key that's located in the same Region as the general purpose bucket that corresponds to the metadata table configuration. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: MetadataTableEncryptionConfiguration, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.table_sse_algorithm

    capo_s3.types.table_sse_algorithm._serialize_xml(
        value["sse_algorithm"], el, "SseAlgorithm"
    )
    if "kms_key_arn" in value:
        SubElement(el, "KmsKeyArn").text = str(value["kms_key_arn"])
