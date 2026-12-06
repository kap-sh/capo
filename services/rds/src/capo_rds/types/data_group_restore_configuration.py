"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupRestoreConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_identifier
    import capo_rds.types.encryption_context_map
    import capo_rds.types.kms_key_id_or_arn


class DataGroupRestoreConfiguration(TypedDict, closed=True):
    data_group_identifier: "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    """<p>The identifier of the data group in the source DB cluster snapshot or automated backup.</p>"""
    additional_encryption_context: NotRequired[
        "capo_rds.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>An optional set of non-secret key-value pairs that contains additional contextual information about the data. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context">Encryption context</a> in the <i>Amazon Web Services Key Management Service Developer Guide</i>.</p>"""
    kms_key_id: NotRequired["capo_rds.types.kms_key_id_or_arn.KmsKeyIdOrArn"]
    """<p>The Amazon Web Services KMS key identifier for the key to use to encrypt the restored data group. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.</p> <p>If you don't specify a KMS key, a data group that has its own KMS key keeps that key, and a data group that uses the KMS key of the DB cluster uses the KMS key of the restored DB cluster.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DataGroupRestoreConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
    )
    if "additional_encryption_context" in value:
        import capo_rds.types.encryption_context_map

        capo_rds.types.encryption_context_map.serialize_query(
            value["additional_encryption_context"],
            pairs,
            f"{key_prefix}AdditionalEncryptionContext",
        )
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KmsKeyId", str(value["kms_key_id"])))


def deserialize_query(el: Element) -> DataGroupRestoreConfiguration:
    out: DataGroupRestoreConfiguration = {}  # type: ignore[typeddict-item]
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    else:
        out["data_group_identifier"] = ""
    child_additional_encryption_context = el.find("AdditionalEncryptionContext")
    if child_additional_encryption_context is not None:
        import capo_rds.types.encryption_context_map

        out["additional_encryption_context"] = (
            capo_rds.types.encryption_context_map.deserialize_query(
                child_additional_encryption_context
            )
        )
    child_kms_key_id = el.find("KmsKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    return out
