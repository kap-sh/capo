"""Generated from Smithy shape ``com.amazonaws.entityresolution#InputSourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.input_source

InputSourceConfig: TypeAlias = list[
    "capo_entityresolution.types.input_source.InputSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InputSourceConfig) -> list:
    import capo_entityresolution.types.input_source

    out: list = []
    for item in value:
        out.append(capo_entityresolution.types.input_source._serialize_json(item))
    return out


def _deserialize_json(data: list) -> InputSourceConfig:
    import capo_entityresolution.types.input_source

    out: InputSourceConfig = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.input_source._deserialize_json(item))
    return out
