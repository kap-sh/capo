"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#S3TablesEncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.boolean
    import capo_elasticsearch_service.types.kms_key_arn


class S3TablesEncryptionConfiguration(TypedDict, closed=True):
    enabled: NotRequired["capo_elasticsearch_service.types.boolean.Boolean"]
    """<p>Whether to encrypt the tables with the AWS KMS key specified in <code>KmsKeyArn</code>. Accepted values true or false</p>"""
    kms_key_arn: NotRequired["capo_elasticsearch_service.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the AWS KMS key to encrypt the tables with. Takes the form <code>arn:aws:kms:region:account-id:key/key-id</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3TablesEncryptionConfiguration) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "kms_key_arn" in value:
        out["KmsKeyArn"] = value["kms_key_arn"]
    return out


def _deserialize_json(data: dict) -> S3TablesEncryptionConfiguration:
    out: S3TablesEncryptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    return out
