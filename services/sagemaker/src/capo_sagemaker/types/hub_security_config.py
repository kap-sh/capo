"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubSecurityConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.kms_key_id


class HubSecurityConfig(TypedDict, closed=True):
    kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The Key Management Service (KMS) customer managed key that encrypts hub content. The key must be an enabled, symmetric encryption, customer managed key in the same Amazon Web Services Region as the hub. In a <code>CreateHub</code> request, you can specify a key ID, key ARN, alias name, or alias ARN. For a key in another account, specify a key ARN or an alias ARN. <code>DescribeHub</code> returns the key ARN. For more information about key identifiers, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id">Key identifiers (KeyId)</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HubSecurityConfig) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> HubSecurityConfig:
    out: HubSecurityConfig = {}  # type: ignore[typeddict-item]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    return out
