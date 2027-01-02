"""Generated from Smithy shape ``com.amazonaws.chime#PhoneNumberError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.error_code
    import capo_chime.types.non_empty_string
    import capo_chime.types.string


class PhoneNumberError(TypedDict, closed=True):
    phone_number_id: NotRequired["capo_chime.types.non_empty_string.NonEmptyString"]
    """<p>The phone number ID for which the action failed.</p>"""
    error_code: NotRequired["capo_chime.types.error_code.ErrorCode"]
    """<p>The error code.</p>"""
    error_message: NotRequired["capo_chime.types.string.String"]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumberError:
    out: PhoneNumberError = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberId") is not None:
        out["phone_number_id"] = data["PhoneNumberId"]
    if data.get("ErrorCode") is not None:
        import capo_chime.types.error_code

        out["error_code"] = capo_chime.types.error_code._deserialize_json(
            data["ErrorCode"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
