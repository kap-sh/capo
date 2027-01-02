"""Generated from Smithy shape ``com.amazonaws.neptunedata#Models``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.ml_config_definition

Models: TypeAlias = list[
    "capo_neptunedata.types.ml_config_definition.MlConfigDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Models:
    import capo_neptunedata.types.ml_config_definition

    out: Models = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.ml_config_definition._deserialize_json(item))
    return out
