"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#SecurityGroupIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snow_device_management.types.security_group_identifier

SecurityGroupIdentifierList: TypeAlias = list[
    "capo_snow_device_management.types.security_group_identifier.SecurityGroupIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecurityGroupIdentifierList:
    import capo_snow_device_management.types.security_group_identifier

    out: SecurityGroupIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snow_device_management.types.security_group_identifier._deserialize_json(
                item
            )
        )
    return out
