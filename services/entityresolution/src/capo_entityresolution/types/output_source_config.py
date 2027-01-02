"""Generated from Smithy shape ``com.amazonaws.entityresolution#OutputSourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.output_source

OutputSourceConfig: TypeAlias = list[
    "capo_entityresolution.types.output_source.OutputSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutputSourceConfig) -> list:
    import capo_entityresolution.types.output_source

    out: list = []
    for item in value:
        out.append(capo_entityresolution.types.output_source._serialize_json(item))
    return out


def _deserialize_json(data: list) -> OutputSourceConfig:
    import capo_entityresolution.types.output_source

    out: OutputSourceConfig = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.output_source._deserialize_json(item))
    return out
