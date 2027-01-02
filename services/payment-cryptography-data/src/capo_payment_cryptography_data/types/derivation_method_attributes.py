"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#DerivationMethodAttributes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.amex_attributes
    import capo_payment_cryptography_data.types.emv2000_attributes
    import capo_payment_cryptography_data.types.emv_common_attributes
    import capo_payment_cryptography_data.types.master_card_attributes
    import capo_payment_cryptography_data.types.visa_attributes


class DerivationMethodAttributesEmvCommonMember(TypedDict, closed=True):
    EmvCommon: (
        "capo_payment_cryptography_data.types.emv_common_attributes.EmvCommonAttributes"
    )


class DerivationMethodAttributesAmexMember(TypedDict, closed=True):
    Amex: "capo_payment_cryptography_data.types.amex_attributes.AmexAttributes"


class DerivationMethodAttributesVisaMember(TypedDict, closed=True):
    Visa: "capo_payment_cryptography_data.types.visa_attributes.VisaAttributes"


class DerivationMethodAttributesEmv2000Member(TypedDict, closed=True):
    Emv2000: "capo_payment_cryptography_data.types.emv2000_attributes.Emv2000Attributes"


class DerivationMethodAttributesMastercardMember(TypedDict, closed=True):
    Mastercard: "capo_payment_cryptography_data.types.master_card_attributes.MasterCardAttributes"


DerivationMethodAttributes: TypeAlias = (
    DerivationMethodAttributesEmvCommonMember
    | DerivationMethodAttributesAmexMember
    | DerivationMethodAttributesVisaMember
    | DerivationMethodAttributesEmv2000Member
    | DerivationMethodAttributesMastercardMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DerivationMethodAttributes) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DerivationMethodAttributes: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "EmvCommon" in value:
        import capo_payment_cryptography_data.types.emv_common_attributes

        return {
            "EmvCommon": capo_payment_cryptography_data.types.emv_common_attributes._serialize_json(
                value["EmvCommon"]
            )
        }
    elif "Amex" in value:
        import capo_payment_cryptography_data.types.amex_attributes

        return {
            "Amex": capo_payment_cryptography_data.types.amex_attributes._serialize_json(
                value["Amex"]
            )
        }
    elif "Visa" in value:
        import capo_payment_cryptography_data.types.visa_attributes

        return {
            "Visa": capo_payment_cryptography_data.types.visa_attributes._serialize_json(
                value["Visa"]
            )
        }
    elif "Emv2000" in value:
        import capo_payment_cryptography_data.types.emv2000_attributes

        return {
            "Emv2000": capo_payment_cryptography_data.types.emv2000_attributes._serialize_json(
                value["Emv2000"]
            )
        }
    elif "Mastercard" in value:
        import capo_payment_cryptography_data.types.master_card_attributes

        return {
            "Mastercard": capo_payment_cryptography_data.types.master_card_attributes._serialize_json(
                value["Mastercard"]
            )
        }
    else:
        raise SerializationError("DerivationMethodAttributes: no variant present")


def _redact_sensitive(value: DerivationMethodAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "EmvCommon" in value:
        import capo_payment_cryptography_data.types.emv_common_attributes

        out["EmvCommon"] = (
            capo_payment_cryptography_data.types.emv_common_attributes._redact_sensitive(
                value["EmvCommon"]
            )
        )
    if "Amex" in value:
        import capo_payment_cryptography_data.types.amex_attributes

        out["Amex"] = (
            capo_payment_cryptography_data.types.amex_attributes._redact_sensitive(
                value["Amex"]
            )
        )
    if "Visa" in value:
        import capo_payment_cryptography_data.types.visa_attributes

        out["Visa"] = (
            capo_payment_cryptography_data.types.visa_attributes._redact_sensitive(
                value["Visa"]
            )
        )
    if "Emv2000" in value:
        import capo_payment_cryptography_data.types.emv2000_attributes

        out["Emv2000"] = (
            capo_payment_cryptography_data.types.emv2000_attributes._redact_sensitive(
                value["Emv2000"]
            )
        )
    if "Mastercard" in value:
        import capo_payment_cryptography_data.types.master_card_attributes

        out["Mastercard"] = (
            capo_payment_cryptography_data.types.master_card_attributes._redact_sensitive(
                value["Mastercard"]
            )
        )
    return out
