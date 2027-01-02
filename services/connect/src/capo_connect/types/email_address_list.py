"""Generated from Smithy shape ``com.amazonaws.connect#EmailAddressList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_address_metadata

EmailAddressList: TypeAlias = list[
    "capo_connect.types.email_address_metadata.EmailAddressMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EmailAddressList:
    import capo_connect.types.email_address_metadata

    out: EmailAddressList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.email_address_metadata._deserialize_json(item))
    return out


def _redact_sensitive(value: EmailAddressList) -> list[Any]:
    import capo_connect.types.email_address_metadata

    return [
        capo_connect.types.email_address_metadata._redact_sensitive(item)
        for item in value
    ]
