"""Generated from Smithy shape ``com.amazonaws.connect#PhoneNumberSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.phone_number
    import capo_connect.types.phone_number_country_code
    import capo_connect.types.phone_number_id
    import capo_connect.types.phone_number_type


class PhoneNumberSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.phone_number_id.PhoneNumberId"]
    """<p>The identifier of the phone number.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the phone number.</p>"""
    phone_number: NotRequired["capo_connect.types.phone_number.PhoneNumber"]
    """<p>The phone number.</p>"""
    phone_number_type: NotRequired[
        "capo_connect.types.phone_number_type.PhoneNumberType"
    ]
    """<p>The type of phone number.</p>"""
    phone_number_country_code: NotRequired[
        "capo_connect.types.phone_number_country_code.PhoneNumberCountryCode"
    ]
    """<p>The ISO country code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumberSummary:
    out: PhoneNumberSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("PhoneNumber") is not None:
        out["phone_number"] = data["PhoneNumber"]
    if data.get("PhoneNumberType") is not None:
        import capo_connect.types.phone_number_type

        out["phone_number_type"] = (
            capo_connect.types.phone_number_type._deserialize_json(
                data["PhoneNumberType"]
            )
        )
    if data.get("PhoneNumberCountryCode") is not None:
        import capo_connect.types.phone_number_country_code

        out["phone_number_country_code"] = (
            capo_connect.types.phone_number_country_code._deserialize_json(
                data["PhoneNumberCountryCode"]
            )
        )
    return out
