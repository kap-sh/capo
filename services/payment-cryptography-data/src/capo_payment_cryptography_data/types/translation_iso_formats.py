"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#TranslationIsoFormats``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.translation_pin_data_as2805_format0
    import capo_payment_cryptography_data.types.translation_pin_data_iso_format034
    import capo_payment_cryptography_data.types.translation_pin_data_iso_format1


class TranslationIsoFormatsIsoFormat0Member(TypedDict, closed=True):
    IsoFormat0: "capo_payment_cryptography_data.types.translation_pin_data_iso_format034.TranslationPinDataIsoFormat034"


class TranslationIsoFormatsIsoFormat1Member(TypedDict, closed=True):
    IsoFormat1: "capo_payment_cryptography_data.types.translation_pin_data_iso_format1.TranslationPinDataIsoFormat1"


class TranslationIsoFormatsIsoFormat3Member(TypedDict, closed=True):
    IsoFormat3: "capo_payment_cryptography_data.types.translation_pin_data_iso_format034.TranslationPinDataIsoFormat034"


class TranslationIsoFormatsIsoFormat4Member(TypedDict, closed=True):
    IsoFormat4: "capo_payment_cryptography_data.types.translation_pin_data_iso_format034.TranslationPinDataIsoFormat034"


class TranslationIsoFormatsAs2805Format0Member(TypedDict, closed=True):
    As2805Format0: "capo_payment_cryptography_data.types.translation_pin_data_as2805_format0.TranslationPinDataAs2805Format0"


TranslationIsoFormats: TypeAlias = (
    TranslationIsoFormatsIsoFormat0Member
    | TranslationIsoFormatsIsoFormat1Member
    | TranslationIsoFormatsIsoFormat3Member
    | TranslationIsoFormatsIsoFormat4Member
    | TranslationIsoFormatsAs2805Format0Member
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: TranslationIsoFormats) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TranslationIsoFormats: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "IsoFormat0" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_iso_format034

        return {
            "IsoFormat0": capo_payment_cryptography_data.types.translation_pin_data_iso_format034._serialize_json(
                value["IsoFormat0"]
            )
        }
    elif "IsoFormat1" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_iso_format1

        return {
            "IsoFormat1": capo_payment_cryptography_data.types.translation_pin_data_iso_format1._serialize_json(
                value["IsoFormat1"]
            )
        }
    elif "IsoFormat3" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_iso_format034

        return {
            "IsoFormat3": capo_payment_cryptography_data.types.translation_pin_data_iso_format034._serialize_json(
                value["IsoFormat3"]
            )
        }
    elif "IsoFormat4" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_iso_format034

        return {
            "IsoFormat4": capo_payment_cryptography_data.types.translation_pin_data_iso_format034._serialize_json(
                value["IsoFormat4"]
            )
        }
    elif "As2805Format0" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_as2805_format0

        return {
            "As2805Format0": capo_payment_cryptography_data.types.translation_pin_data_as2805_format0._serialize_json(
                value["As2805Format0"]
            )
        }
    else:
        raise SerializationError("TranslationIsoFormats: no variant present")


def _redact_sensitive(value: TranslationIsoFormats) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "IsoFormat0" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_iso_format034

        out["IsoFormat0"] = (
            capo_payment_cryptography_data.types.translation_pin_data_iso_format034._redact_sensitive(
                value["IsoFormat0"]
            )
        )
    if "IsoFormat3" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_iso_format034

        out["IsoFormat3"] = (
            capo_payment_cryptography_data.types.translation_pin_data_iso_format034._redact_sensitive(
                value["IsoFormat3"]
            )
        )
    if "IsoFormat4" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_iso_format034

        out["IsoFormat4"] = (
            capo_payment_cryptography_data.types.translation_pin_data_iso_format034._redact_sensitive(
                value["IsoFormat4"]
            )
        )
    if "As2805Format0" in value:
        import capo_payment_cryptography_data.types.translation_pin_data_as2805_format0

        out["As2805Format0"] = (
            capo_payment_cryptography_data.types.translation_pin_data_as2805_format0._redact_sensitive(
                value["As2805Format0"]
            )
        )
    return out
