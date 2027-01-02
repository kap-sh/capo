"""Generated from Smithy shape ``com.amazonaws.pinpointemail#ConfigurationSetNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.configuration_set_name

ConfigurationSetNameList: TypeAlias = list[
    "capo_pinpoint_email.types.configuration_set_name.ConfigurationSetName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationSetNameList:
    return [item for item in data if item is not None]
