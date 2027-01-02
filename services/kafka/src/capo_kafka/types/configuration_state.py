"""Generated from Smithy shape ``com.amazonaws.kafka#ConfigurationState``."""

from typing import Literal, TypeAlias, cast

"""<p>The state of a configuration.</p>"""
ConfigurationState: TypeAlias = Literal[
    "ACTIVE",
    "DELETING",
    "DELETE_FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConfigurationState:
    return cast(ConfigurationState, data)
