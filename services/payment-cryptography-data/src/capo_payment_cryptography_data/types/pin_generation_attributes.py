"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#PinGenerationAttributes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.ibm3624_natural_pin
    import capo_payment_cryptography_data.types.ibm3624_pin_from_offset
    import capo_payment_cryptography_data.types.ibm3624_pin_offset
    import capo_payment_cryptography_data.types.ibm3624_random_pin
    import capo_payment_cryptography_data.types.visa_pin
    import capo_payment_cryptography_data.types.visa_pin_verification_value


class PinGenerationAttributesVisaPinMember(TypedDict, closed=True):
    VisaPin: "capo_payment_cryptography_data.types.visa_pin.VisaPin"


class PinGenerationAttributesVisaPinVerificationValueMember(TypedDict, closed=True):
    VisaPinVerificationValue: "capo_payment_cryptography_data.types.visa_pin_verification_value.VisaPinVerificationValue"


class PinGenerationAttributesIbm3624PinOffsetMember(TypedDict, closed=True):
    Ibm3624PinOffset: (
        "capo_payment_cryptography_data.types.ibm3624_pin_offset.Ibm3624PinOffset"
    )


class PinGenerationAttributesIbm3624NaturalPinMember(TypedDict, closed=True):
    Ibm3624NaturalPin: (
        "capo_payment_cryptography_data.types.ibm3624_natural_pin.Ibm3624NaturalPin"
    )


class PinGenerationAttributesIbm3624RandomPinMember(TypedDict, closed=True):
    Ibm3624RandomPin: (
        "capo_payment_cryptography_data.types.ibm3624_random_pin.Ibm3624RandomPin"
    )


class PinGenerationAttributesIbm3624PinFromOffsetMember(TypedDict, closed=True):
    Ibm3624PinFromOffset: "capo_payment_cryptography_data.types.ibm3624_pin_from_offset.Ibm3624PinFromOffset"


PinGenerationAttributes: TypeAlias = (
    PinGenerationAttributesVisaPinMember
    | PinGenerationAttributesVisaPinVerificationValueMember
    | PinGenerationAttributesIbm3624PinOffsetMember
    | PinGenerationAttributesIbm3624NaturalPinMember
    | PinGenerationAttributesIbm3624RandomPinMember
    | PinGenerationAttributesIbm3624PinFromOffsetMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PinGenerationAttributes) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PinGenerationAttributes: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "VisaPin" in value:
        import capo_payment_cryptography_data.types.visa_pin

        return {
            "VisaPin": capo_payment_cryptography_data.types.visa_pin._serialize_json(
                value["VisaPin"]
            )
        }
    elif "VisaPinVerificationValue" in value:
        import capo_payment_cryptography_data.types.visa_pin_verification_value

        return {
            "VisaPinVerificationValue": capo_payment_cryptography_data.types.visa_pin_verification_value._serialize_json(
                value["VisaPinVerificationValue"]
            )
        }
    elif "Ibm3624PinOffset" in value:
        import capo_payment_cryptography_data.types.ibm3624_pin_offset

        return {
            "Ibm3624PinOffset": capo_payment_cryptography_data.types.ibm3624_pin_offset._serialize_json(
                value["Ibm3624PinOffset"]
            )
        }
    elif "Ibm3624NaturalPin" in value:
        import capo_payment_cryptography_data.types.ibm3624_natural_pin

        return {
            "Ibm3624NaturalPin": capo_payment_cryptography_data.types.ibm3624_natural_pin._serialize_json(
                value["Ibm3624NaturalPin"]
            )
        }
    elif "Ibm3624RandomPin" in value:
        import capo_payment_cryptography_data.types.ibm3624_random_pin

        return {
            "Ibm3624RandomPin": capo_payment_cryptography_data.types.ibm3624_random_pin._serialize_json(
                value["Ibm3624RandomPin"]
            )
        }
    elif "Ibm3624PinFromOffset" in value:
        import capo_payment_cryptography_data.types.ibm3624_pin_from_offset

        return {
            "Ibm3624PinFromOffset": capo_payment_cryptography_data.types.ibm3624_pin_from_offset._serialize_json(
                value["Ibm3624PinFromOffset"]
            )
        }
    else:
        raise SerializationError("PinGenerationAttributes: no variant present")


def _redact_sensitive(value: PinGenerationAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "VisaPinVerificationValue" in value:
        import capo_payment_cryptography_data.types.visa_pin_verification_value

        out["VisaPinVerificationValue"] = (
            capo_payment_cryptography_data.types.visa_pin_verification_value._redact_sensitive(
                value["VisaPinVerificationValue"]
            )
        )
    if "Ibm3624PinOffset" in value:
        import capo_payment_cryptography_data.types.ibm3624_pin_offset

        out["Ibm3624PinOffset"] = (
            capo_payment_cryptography_data.types.ibm3624_pin_offset._redact_sensitive(
                value["Ibm3624PinOffset"]
            )
        )
    if "Ibm3624NaturalPin" in value:
        import capo_payment_cryptography_data.types.ibm3624_natural_pin

        out["Ibm3624NaturalPin"] = (
            capo_payment_cryptography_data.types.ibm3624_natural_pin._redact_sensitive(
                value["Ibm3624NaturalPin"]
            )
        )
    if "Ibm3624RandomPin" in value:
        import capo_payment_cryptography_data.types.ibm3624_random_pin

        out["Ibm3624RandomPin"] = (
            capo_payment_cryptography_data.types.ibm3624_random_pin._redact_sensitive(
                value["Ibm3624RandomPin"]
            )
        )
    if "Ibm3624PinFromOffset" in value:
        import capo_payment_cryptography_data.types.ibm3624_pin_from_offset

        out["Ibm3624PinFromOffset"] = (
            capo_payment_cryptography_data.types.ibm3624_pin_from_offset._redact_sensitive(
                value["Ibm3624PinFromOffset"]
            )
        )
    return out
