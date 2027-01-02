"""Generated from Smithy shape ``com.amazonaws.mq#__listOfConfigurationId``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.configuration_id

__listOfConfigurationId: TypeAlias = list[
    "capo_mq.types.configuration_id.ConfigurationId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfConfigurationId:
    import capo_mq.types.configuration_id

    out: __listOfConfigurationId = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.configuration_id._deserialize_json(item))
    return out
