"""Generated from Smithy shape ``com.amazonaws.pipes#SingleMeasureMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pipes.types.single_measure_mapping

SingleMeasureMappings: TypeAlias = list[
    "capo_pipes.types.single_measure_mapping.SingleMeasureMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SingleMeasureMappings) -> list:
    import capo_pipes.types.single_measure_mapping

    out: list = []
    for item in value:
        out.append(capo_pipes.types.single_measure_mapping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SingleMeasureMappings:
    import capo_pipes.types.single_measure_mapping

    out: SingleMeasureMappings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pipes.types.single_measure_mapping._deserialize_json(item))
    return out
