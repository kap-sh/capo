"""Generated from Smithy shape ``com.amazonaws.batch#Ulimits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.ulimit

Ulimits: TypeAlias = list["capo_batch.types.ulimit.Ulimit"]


# --- restJson1 ser/de ---
def _serialize_json(value: Ulimits) -> list:
    import capo_batch.types.ulimit

    out: list = []
    for item in value:
        out.append(capo_batch.types.ulimit._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Ulimits:
    import capo_batch.types.ulimit

    out: Ulimits = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.ulimit._deserialize_json(item))
    return out
