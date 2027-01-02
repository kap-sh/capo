"""Generated from Smithy shape ``com.amazonaws.chime#BatchUpdatePhoneNumberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.phone_number_error_list


class BatchUpdatePhoneNumberResponse(TypedDict, closed=True):
    phone_number_errors: NotRequired[
        "capo_chime.types.phone_number_error_list.PhoneNumberErrorList"
    ]
    """<p>If the action fails for one or more of the phone numbers in the request, a list of the phone numbers is returned, along with error codes and error messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdatePhoneNumberResponse:
    out: BatchUpdatePhoneNumberResponse = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberErrors") is not None:
        import capo_chime.types.phone_number_error_list

        out["phone_number_errors"] = (
            capo_chime.types.phone_number_error_list._deserialize_json(
                data["PhoneNumberErrors"]
            )
        )
    return out
