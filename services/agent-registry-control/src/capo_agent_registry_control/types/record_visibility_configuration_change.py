"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationChange``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a pending record visibility configuration change. It can be one of the following values:</p> <ul> <li> <p> <code>PUT</code> – Adds a configuration or replaces the whole existing configuration.</p> </li> <li> <p> <code>DELETE</code> – Removes the configuration.</p> </li> </ul>"""
RecordVisibilityConfigurationChange: TypeAlias = Literal[
    "PUT",
    "DELETE",
]


# --- restJson1 ser/de ---
def serialize_json(value: RecordVisibilityConfigurationChange) -> str:
    return value


def deserialize_json(data: str) -> RecordVisibilityConfigurationChange:
    return cast(RecordVisibilityConfigurationChange, data)
