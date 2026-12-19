"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#PinVerificationAttributes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    DeserializationError,
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.ibm3624_pin_verification
    import capo_payment_cryptography_data.types.stored_pin_block_verification
    import capo_payment_cryptography_data.types.visa_pin_verification


class PinVerificationAttributesVisaPinMember(TypedDict, closed=True):
    VisaPin: (
        "capo_payment_cryptography_data.types.visa_pin_verification.VisaPinVerification"
    )


class PinVerificationAttributesIbm3624PinMember(TypedDict, closed=True):
    Ibm3624Pin: "capo_payment_cryptography_data.types.ibm3624_pin_verification.Ibm3624PinVerification"


class PinVerificationAttributesStoredPinBlockMember(TypedDict, closed=True):
    StoredPinBlock: "capo_payment_cryptography_data.types.stored_pin_block_verification.StoredPinBlockVerification"


PinVerificationAttributes: TypeAlias = (
    PinVerificationAttributesVisaPinMember
    | PinVerificationAttributesIbm3624PinMember
    | PinVerificationAttributesStoredPinBlockMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: PinVerificationAttributes) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PinVerificationAttributes: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "VisaPin" in value:
        import capo_payment_cryptography_data.types.visa_pin_verification

        return {
            "VisaPin": capo_payment_cryptography_data.types.visa_pin_verification.serialize_json(
                value["VisaPin"]
            )
        }
    elif "Ibm3624Pin" in value:
        import capo_payment_cryptography_data.types.ibm3624_pin_verification

        return {
            "Ibm3624Pin": capo_payment_cryptography_data.types.ibm3624_pin_verification.serialize_json(
                value["Ibm3624Pin"]
            )
        }
    elif "StoredPinBlock" in value:
        import capo_payment_cryptography_data.types.stored_pin_block_verification

        return {
            "StoredPinBlock": capo_payment_cryptography_data.types.stored_pin_block_verification.serialize_json(
                value["StoredPinBlock"]
            )
        }
    else:
        raise SerializationError("PinVerificationAttributes: no variant present")


def deserialize_json(data: dict) -> PinVerificationAttributes:
    if data.get("VisaPin") is not None:
        import capo_payment_cryptography_data.types.visa_pin_verification

        return {
            "VisaPin": capo_payment_cryptography_data.types.visa_pin_verification.deserialize_json(
                data["VisaPin"]
            )
        }
    elif data.get("Ibm3624Pin") is not None:
        import capo_payment_cryptography_data.types.ibm3624_pin_verification

        return {
            "Ibm3624Pin": capo_payment_cryptography_data.types.ibm3624_pin_verification.deserialize_json(
                data["Ibm3624Pin"]
            )
        }
    elif data.get("StoredPinBlock") is not None:
        import capo_payment_cryptography_data.types.stored_pin_block_verification

        return {
            "StoredPinBlock": capo_payment_cryptography_data.types.stored_pin_block_verification.deserialize_json(
                data["StoredPinBlock"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "PinVerificationAttributes: no recognized variant key"
        )


def redact_sensitive(value: PinVerificationAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "VisaPin" in value:
        import capo_payment_cryptography_data.types.visa_pin_verification

        out["VisaPin"] = (
            capo_payment_cryptography_data.types.visa_pin_verification.redact_sensitive(
                value["VisaPin"]
            )
        )
    if "Ibm3624Pin" in value:
        import capo_payment_cryptography_data.types.ibm3624_pin_verification

        out["Ibm3624Pin"] = (
            capo_payment_cryptography_data.types.ibm3624_pin_verification.redact_sensitive(
                value["Ibm3624Pin"]
            )
        )
    if "StoredPinBlock" in value:
        import capo_payment_cryptography_data.types.stored_pin_block_verification

        out["StoredPinBlock"] = (
            capo_payment_cryptography_data.types.stored_pin_block_verification.redact_sensitive(
                value["StoredPinBlock"]
            )
        )
    return out
