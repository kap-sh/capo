"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesEncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.kms_key_arn


class SystemTablesEncryptionConfiguration(TypedDict, closed=True):
    kms_key_arn: NotRequired["capo_emr.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the customer managed KMS key that encrypts the system tables. Specify the full key ARN; key aliases and key IDs are not accepted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemTablesEncryptionConfiguration) -> dict:
    out: dict = {}
    if "kms_key_arn" in value:
        out["KmsKeyArn"] = value["kms_key_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SystemTablesEncryptionConfiguration:
    out: SystemTablesEncryptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    return out
