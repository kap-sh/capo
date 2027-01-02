"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationEncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.key_id
    import capo_kinesis_analytics_v2.types.key_type


class ApplicationEncryptionConfiguration(TypedDict, closed=True):
    key_id: NotRequired["capo_kinesis_analytics_v2.types.key_id.KeyId"]
    """<p>The key ARN, key ID, alias ARN, or alias name of the KMS key used for encryption at rest.</p>"""
    key_type: "capo_kinesis_analytics_v2.types.key_type.KeyType"
    """<p>Specifies the type of key used for encryption at rest.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationEncryptionConfiguration) -> dict:
    out: dict = {}
    if "key_id" in value:
        out["KeyId"] = value["key_id"]
    import capo_kinesis_analytics_v2.types.key_type

    out["KeyType"] = capo_kinesis_analytics_v2.types.key_type._serialize_aws_json_1_1(
        value["key_type"]
    )
    return out
