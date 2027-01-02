"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ReceiverConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.receiver_configuration

ReceiverConfigurationsList: TypeAlias = list[
    "capo_cleanrooms.types.receiver_configuration.ReceiverConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReceiverConfigurationsList:
    import capo_cleanrooms.types.receiver_configuration

    out: ReceiverConfigurationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.receiver_configuration._deserialize_json(item))
    return out
