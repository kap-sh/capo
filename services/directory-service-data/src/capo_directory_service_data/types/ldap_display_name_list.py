"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#LdapDisplayNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service_data.types.ldap_display_name

LdapDisplayNameList: TypeAlias = list[
    "capo_directory_service_data.types.ldap_display_name.LdapDisplayName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LdapDisplayNameList) -> list:
    return list(value)
