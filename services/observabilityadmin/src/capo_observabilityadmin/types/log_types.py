"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#LogTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.log_type

LogTypes: TypeAlias = list["capo_observabilityadmin.types.log_type.LogType"]


# --- restJson1 ser/de ---
def _serialize_json(value: LogTypes) -> list:
    import capo_observabilityadmin.types.log_type

    out: list = []
    for item in value:
        out.append(capo_observabilityadmin.types.log_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> LogTypes:
    import capo_observabilityadmin.types.log_type

    out: LogTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_observabilityadmin.types.log_type._deserialize_json(item))
    return out
