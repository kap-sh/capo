"""Generated from Smithy shape ``com.amazonaws.connect#ContactDataRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_data_request

ContactDataRequestList: TypeAlias = list[
    "capo_connect.types.contact_data_request.ContactDataRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactDataRequestList) -> list:
    import capo_connect.types.contact_data_request

    out: list = []
    for item in value:
        out.append(capo_connect.types.contact_data_request._serialize_json(item))
    return out
