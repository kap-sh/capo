"""Generated from Smithy shape ``com.amazonaws.connect#OptionalEmailAddressRecipientList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_address_info

OptionalEmailAddressRecipientList: TypeAlias = list[
    "capo_connect.types.email_address_info.EmailAddressInfo"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OptionalEmailAddressRecipientList) -> list:
    import capo_connect.types.email_address_info

    out: list = []
    for item in value:
        out.append(capo_connect.types.email_address_info._serialize_json(item))
    return out


def _redact_sensitive(value: OptionalEmailAddressRecipientList) -> list[Any]:
    import capo_connect.types.email_address_info

    return [
        capo_connect.types.email_address_info._redact_sensitive(item) for item in value
    ]
