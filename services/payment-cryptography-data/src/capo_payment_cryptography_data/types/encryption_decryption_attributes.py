"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#EncryptionDecryptionAttributes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    DeserializationError,
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.asymmetric_encryption_attributes
    import capo_payment_cryptography_data.types.dukpt_encryption_attributes
    import capo_payment_cryptography_data.types.emv_encryption_attributes
    import capo_payment_cryptography_data.types.symmetric_encryption_attributes
    import capo_payment_cryptography_data.types.zka_decrypt_attributes
    import capo_payment_cryptography_data.types.zka_encrypt_attributes


class EncryptionDecryptionAttributesSymmetricMember(TypedDict, closed=True):
    Symmetric: "capo_payment_cryptography_data.types.symmetric_encryption_attributes.SymmetricEncryptionAttributes"


class EncryptionDecryptionAttributesAsymmetricMember(TypedDict, closed=True):
    Asymmetric: "capo_payment_cryptography_data.types.asymmetric_encryption_attributes.AsymmetricEncryptionAttributes"


class EncryptionDecryptionAttributesDukptMember(TypedDict, closed=True):
    Dukpt: "capo_payment_cryptography_data.types.dukpt_encryption_attributes.DukptEncryptionAttributes"


class EncryptionDecryptionAttributesEmvMember(TypedDict, closed=True):
    Emv: "capo_payment_cryptography_data.types.emv_encryption_attributes.EmvEncryptionAttributes"


class EncryptionDecryptionAttributesZkaEncryptMember(TypedDict, closed=True):
    ZkaEncrypt: "capo_payment_cryptography_data.types.zka_encrypt_attributes.ZkaEncryptAttributes"


class EncryptionDecryptionAttributesZkaDecryptMember(TypedDict, closed=True):
    ZkaDecrypt: "capo_payment_cryptography_data.types.zka_decrypt_attributes.ZkaDecryptAttributes"


EncryptionDecryptionAttributes: TypeAlias = (
    EncryptionDecryptionAttributesSymmetricMember
    | EncryptionDecryptionAttributesAsymmetricMember
    | EncryptionDecryptionAttributesDukptMember
    | EncryptionDecryptionAttributesEmvMember
    | EncryptionDecryptionAttributesZkaEncryptMember
    | EncryptionDecryptionAttributesZkaDecryptMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: EncryptionDecryptionAttributes) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EncryptionDecryptionAttributes: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Symmetric" in value:
        import capo_payment_cryptography_data.types.symmetric_encryption_attributes

        return {
            "Symmetric": capo_payment_cryptography_data.types.symmetric_encryption_attributes.serialize_json(
                value["Symmetric"]
            )
        }
    elif "Asymmetric" in value:
        import capo_payment_cryptography_data.types.asymmetric_encryption_attributes

        return {
            "Asymmetric": capo_payment_cryptography_data.types.asymmetric_encryption_attributes.serialize_json(
                value["Asymmetric"]
            )
        }
    elif "Dukpt" in value:
        import capo_payment_cryptography_data.types.dukpt_encryption_attributes

        return {
            "Dukpt": capo_payment_cryptography_data.types.dukpt_encryption_attributes.serialize_json(
                value["Dukpt"]
            )
        }
    elif "Emv" in value:
        import capo_payment_cryptography_data.types.emv_encryption_attributes

        return {
            "Emv": capo_payment_cryptography_data.types.emv_encryption_attributes.serialize_json(
                value["Emv"]
            )
        }
    elif "ZkaEncrypt" in value:
        import capo_payment_cryptography_data.types.zka_encrypt_attributes

        return {
            "ZkaEncrypt": capo_payment_cryptography_data.types.zka_encrypt_attributes.serialize_json(
                value["ZkaEncrypt"]
            )
        }
    elif "ZkaDecrypt" in value:
        import capo_payment_cryptography_data.types.zka_decrypt_attributes

        return {
            "ZkaDecrypt": capo_payment_cryptography_data.types.zka_decrypt_attributes.serialize_json(
                value["ZkaDecrypt"]
            )
        }
    else:
        raise SerializationError("EncryptionDecryptionAttributes: no variant present")


def deserialize_json(data: dict) -> EncryptionDecryptionAttributes:
    if data.get("Symmetric") is not None:
        import capo_payment_cryptography_data.types.symmetric_encryption_attributes

        return {
            "Symmetric": capo_payment_cryptography_data.types.symmetric_encryption_attributes.deserialize_json(
                data["Symmetric"]
            )
        }
    elif data.get("Asymmetric") is not None:
        import capo_payment_cryptography_data.types.asymmetric_encryption_attributes

        return {
            "Asymmetric": capo_payment_cryptography_data.types.asymmetric_encryption_attributes.deserialize_json(
                data["Asymmetric"]
            )
        }
    elif data.get("Dukpt") is not None:
        import capo_payment_cryptography_data.types.dukpt_encryption_attributes

        return {
            "Dukpt": capo_payment_cryptography_data.types.dukpt_encryption_attributes.deserialize_json(
                data["Dukpt"]
            )
        }
    elif data.get("Emv") is not None:
        import capo_payment_cryptography_data.types.emv_encryption_attributes

        return {
            "Emv": capo_payment_cryptography_data.types.emv_encryption_attributes.deserialize_json(
                data["Emv"]
            )
        }
    elif data.get("ZkaEncrypt") is not None:
        import capo_payment_cryptography_data.types.zka_encrypt_attributes

        return {
            "ZkaEncrypt": capo_payment_cryptography_data.types.zka_encrypt_attributes.deserialize_json(
                data["ZkaEncrypt"]
            )
        }
    elif data.get("ZkaDecrypt") is not None:
        import capo_payment_cryptography_data.types.zka_decrypt_attributes

        return {
            "ZkaDecrypt": capo_payment_cryptography_data.types.zka_decrypt_attributes.deserialize_json(
                data["ZkaDecrypt"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "EncryptionDecryptionAttributes: no recognized variant key"
        )


def redact_sensitive(value: EncryptionDecryptionAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "Symmetric" in value:
        import capo_payment_cryptography_data.types.symmetric_encryption_attributes

        out["Symmetric"] = (
            capo_payment_cryptography_data.types.symmetric_encryption_attributes.redact_sensitive(
                value["Symmetric"]
            )
        )
    if "Dukpt" in value:
        import capo_payment_cryptography_data.types.dukpt_encryption_attributes

        out["Dukpt"] = (
            capo_payment_cryptography_data.types.dukpt_encryption_attributes.redact_sensitive(
                value["Dukpt"]
            )
        )
    if "Emv" in value:
        import capo_payment_cryptography_data.types.emv_encryption_attributes

        out["Emv"] = (
            capo_payment_cryptography_data.types.emv_encryption_attributes.redact_sensitive(
                value["Emv"]
            )
        )
    if "ZkaEncrypt" in value:
        import capo_payment_cryptography_data.types.zka_encrypt_attributes

        out["ZkaEncrypt"] = (
            capo_payment_cryptography_data.types.zka_encrypt_attributes.redact_sensitive(
                value["ZkaEncrypt"]
            )
        )
    if "ZkaDecrypt" in value:
        import capo_payment_cryptography_data.types.zka_decrypt_attributes

        out["ZkaDecrypt"] = (
            capo_payment_cryptography_data.types.zka_decrypt_attributes.redact_sensitive(
                value["ZkaDecrypt"]
            )
        )
    return out
