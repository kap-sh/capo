"""Generated from Smithy shape ``com.amazonaws.connect#EmailAddressConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_address_config

EmailAddressConfigList: TypeAlias = list[
    "capo_connect.types.email_address_config.EmailAddressConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailAddressConfigList) -> list:
    import capo_connect.types.email_address_config

    out: list = []
    for item in value:
        out.append(capo_connect.types.email_address_config._serialize_json(item))
    return out
