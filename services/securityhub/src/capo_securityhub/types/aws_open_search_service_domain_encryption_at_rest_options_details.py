"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails(TypedDict, closed=True):
    enabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether encryption at rest is enabled.</p>"""
    kms_key_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The KMS key ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails,
) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails:
    out: AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    return out
