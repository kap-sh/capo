"""Generated from Smithy shape ``com.amazonaws.chime#ListSupportedPhoneNumberCountriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.phone_number_product_type


class ListSupportedPhoneNumberCountriesRequest(TypedDict, closed=True):
    product_type: "capo_chime.types.phone_number_product_type.PhoneNumberProductType"
    """<p>The phone number product type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListSupportedPhoneNumberCountriesRequest) -> dict:
    out: dict = {}
    return out
