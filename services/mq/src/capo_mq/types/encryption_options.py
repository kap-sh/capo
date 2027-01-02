"""Generated from Smithy shape ``com.amazonaws.mq#EncryptionOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean
    import capo_mq.types.__string


class EncryptionOptions(TypedDict, closed=True):
    kms_key_id: NotRequired["capo_mq.types.__string.__string"]
    """<p>The customer master key (CMK) to use for the A KMS (KMS). This key is used to encrypt your data at rest. If not provided, Amazon MQ will use a default CMK to encrypt your data.</p>"""
    use_aws_owned_key: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables the use of an Amazon Web Services owned CMK using KMS (KMS). Set to true by default, if no value is provided, for example, for RabbitMQ brokers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionOptions) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "use_aws_owned_key" in value:
        out["useAwsOwnedKey"] = value["use_aws_owned_key"]
    return out


def _deserialize_json(data: dict) -> EncryptionOptions:
    out: EncryptionOptions = {}  # type: ignore[typeddict-item]
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("useAwsOwnedKey") is not None:
        out["use_aws_owned_key"] = data["useAwsOwnedKey"]
    return out
