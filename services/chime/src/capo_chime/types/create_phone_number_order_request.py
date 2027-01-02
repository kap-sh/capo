"""Generated from Smithy shape ``com.amazonaws.chime#CreatePhoneNumberOrderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.e164_phone_number_list
    import capo_chime.types.phone_number_product_type


class CreatePhoneNumberOrderRequest(TypedDict, closed=True):
    product_type: "capo_chime.types.phone_number_product_type.PhoneNumberProductType"
    """<p>The phone number product type.</p>"""
    e164_phone_numbers: "capo_chime.types.e164_phone_number_list.E164PhoneNumberList"
    """<p>List of phone numbers, in E.164 format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePhoneNumberOrderRequest) -> dict:
    out: dict = {}
    import capo_chime.types.phone_number_product_type

    out["ProductType"] = capo_chime.types.phone_number_product_type._serialize_json(
        value["product_type"]
    )
    import capo_chime.types.e164_phone_number_list

    out["E164PhoneNumbers"] = capo_chime.types.e164_phone_number_list._serialize_json(
        value["e164_phone_numbers"]
    )
    return out


def _redact_sensitive(value: CreatePhoneNumberOrderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "e164_phone_numbers" in value:
        import capo_chime.types.e164_phone_number_list

        out["e164_phone_numbers"] = (
            capo_chime.types.e164_phone_number_list._redact_sensitive(
                value["e164_phone_numbers"]
            )
        )
    return out
