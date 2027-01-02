"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfConfigurationRevision``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.configuration_revision

__listOfConfigurationRevision: TypeAlias = list[
    "capo_kafka.types.configuration_revision.ConfigurationRevision"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfConfigurationRevision:
    import capo_kafka.types.configuration_revision

    out: __listOfConfigurationRevision = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.configuration_revision._deserialize_json(item))
    return out
