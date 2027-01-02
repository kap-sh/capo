"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#AccessControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.access_control

AccessControls: TypeAlias = list[
    "capo_elastic_transcoder.types.access_control.AccessControl"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControls) -> list:
    return list(value)


def _deserialize_json(data: list) -> AccessControls:
    return [item for item in data if item is not None]
