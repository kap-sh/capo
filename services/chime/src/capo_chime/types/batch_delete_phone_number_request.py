"""Generated from Smithy shape ``com.amazonaws.chime#BatchDeletePhoneNumberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string_list


class BatchDeletePhoneNumberRequest(TypedDict, closed=True):
    phone_number_ids: "capo_chime.types.non_empty_string_list.NonEmptyStringList"
    """<p>List of phone number IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeletePhoneNumberRequest) -> dict:
    out: dict = {}
    import capo_chime.types.non_empty_string_list

    out["PhoneNumberIds"] = capo_chime.types.non_empty_string_list._serialize_json(
        value["phone_number_ids"]
    )
    return out
