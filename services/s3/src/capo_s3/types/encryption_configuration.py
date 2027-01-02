"""Generated from Smithy shape ``com.amazonaws.s3#EncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.replica_kms_key_id
    import capo_s3.types.use_source_multi_region_key


class EncryptionConfiguration(TypedDict, closed=True):
    replica_kms_key_id: NotRequired["capo_s3.types.replica_kms_key_id.ReplicaKmsKeyID"]
    """<p>Specifies the ID (Key ARN or Alias ARN) of the customer managed Amazon Web Services KMS key stored in Amazon Web Services Key Management Service (KMS) for the destination bucket. Amazon S3 uses this key to encrypt replica objects. Amazon S3 only supports symmetric encryption KMS keys. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html">Asymmetric keys in Amazon Web Services KMS</a> in the <i>Amazon Web Services Key Management Service Developer Guide</i>.</p>"""
    use_source_multi_region_key: NotRequired[
        "capo_s3.types.use_source_multi_region_key.UseSourceMultiRegionKey"
    ]
    """<p>Specifies whether Amazon S3 uses the related multi-Region KMS key in the destination Amazon Web Services Region to encrypt the replica.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: EncryptionConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "replica_kms_key_id" in value:
        SubElement(el, "ReplicaKmsKeyID").text = str(value["replica_kms_key_id"])
    if "use_source_multi_region_key" in value:
        import capo_s3.types.use_source_multi_region_key

        capo_s3.types.use_source_multi_region_key._serialize_xml(
            value["use_source_multi_region_key"], el, "UseSourceMultiRegionKey"
        )


def _deserialize_xml(el: Element) -> EncryptionConfiguration:
    out: EncryptionConfiguration = {}  # type: ignore[typeddict-item]
    child_replica_kms_key_id = el.find("ReplicaKmsKeyID")
    if child_replica_kms_key_id is not None:
        out["replica_kms_key_id"] = str(child_replica_kms_key_id.text or "")
    child_use_source_multi_region_key = el.find("UseSourceMultiRegionKey")
    if child_use_source_multi_region_key is not None:
        import capo_s3.types.use_source_multi_region_key

        out["use_source_multi_region_key"] = (
            capo_s3.types.use_source_multi_region_key._deserialize_xml(
                child_use_source_multi_region_key
            )
        )
    return out
