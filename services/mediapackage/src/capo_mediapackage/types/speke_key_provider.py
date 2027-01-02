"""Generated from Smithy shape ``com.amazonaws.mediapackage#SpekeKeyProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__list_of__string
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.encryption_contract_configuration


class SpekeKeyProvider(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_mediapackage.types.__string.__string"]
    """An Amazon Resource Name (ARN) of a Certificate Manager certificate that MediaPackage will use for enforcing secure end-to-end data transfer with the key provider service."""
    encryption_contract_configuration: NotRequired[
        "capo_mediapackage.types.encryption_contract_configuration.EncryptionContractConfiguration"
    ]
    resource_id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The resource ID to include in key requests."""
    role_arn: NotRequired["capo_mediapackage.types.__string.__string"]
    """An Amazon Resource Name (ARN) of an IAM role that AWS Elemental MediaPackage will assume when accessing the key provider service."""
    system_ids: NotRequired[
        "capo_mediapackage.types.__list_of__string.__listOf__string"
    ]
    """The system IDs to include in key requests."""
    url: NotRequired["capo_mediapackage.types.__string.__string"]
    """The URL of the external key provider service."""


# --- restJson1 ser/de ---
def _serialize_json(value: SpekeKeyProvider) -> dict:
    out: dict = {}
    if "certificate_arn" in value:
        out["certificateArn"] = value["certificate_arn"]
    if "encryption_contract_configuration" in value:
        import capo_mediapackage.types.encryption_contract_configuration

        out["encryptionContractConfiguration"] = (
            capo_mediapackage.types.encryption_contract_configuration._serialize_json(
                value["encryption_contract_configuration"]
            )
        )
    if "resource_id" in value:
        out["resourceId"] = value["resource_id"]
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "system_ids" in value:
        import capo_mediapackage.types.__list_of__string

        out["systemIds"] = capo_mediapackage.types.__list_of__string._serialize_json(
            value["system_ids"]
        )
    if "url" in value:
        out["url"] = value["url"]
    return out


def _deserialize_json(data: dict) -> SpekeKeyProvider:
    out: SpekeKeyProvider = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("encryptionContractConfiguration") is not None:
        import capo_mediapackage.types.encryption_contract_configuration

        out["encryption_contract_configuration"] = (
            capo_mediapackage.types.encryption_contract_configuration._deserialize_json(
                data["encryptionContractConfiguration"]
            )
        )
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("systemIds") is not None:
        import capo_mediapackage.types.__list_of__string

        out["system_ids"] = capo_mediapackage.types.__list_of__string._deserialize_json(
            data["systemIds"]
        )
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
