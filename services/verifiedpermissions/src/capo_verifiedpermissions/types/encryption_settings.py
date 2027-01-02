"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#EncryptionSettings``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_verifiedpermissions.errors import SerializationError
from capo_verifiedpermissions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.kms_encryption_settings


class EncryptionSettingsKmsEncryptionSettingsMember(TypedDict, closed=True):
    kmsEncryptionSettings: (
        "capo_verifiedpermissions.types.kms_encryption_settings.KmsEncryptionSettings"
    )


class EncryptionSettingsDefaultMember(TypedDict, closed=True):
    default: "None"


EncryptionSettings: TypeAlias = (
    EncryptionSettingsKmsEncryptionSettingsMember
    | EncryptionSettingsDefaultMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EncryptionSettings) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EncryptionSettings: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "kmsEncryptionSettings" in value:
        import capo_verifiedpermissions.types.kms_encryption_settings

        return {
            "kmsEncryptionSettings": capo_verifiedpermissions.types.kms_encryption_settings._serialize_aws_json_1_0(
                value["kmsEncryptionSettings"]
            )
        }
    elif "default" in value:
        return {"default": {}}
    else:
        raise SerializationError("EncryptionSettings: no variant present")
