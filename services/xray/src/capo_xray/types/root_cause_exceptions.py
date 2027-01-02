"""Generated from Smithy shape ``com.amazonaws.xray#RootCauseExceptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.root_cause_exception

RootCauseExceptions: TypeAlias = list[
    "capo_xray.types.root_cause_exception.RootCauseException"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RootCauseExceptions:
    import capo_xray.types.root_cause_exception

    out: RootCauseExceptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.root_cause_exception._deserialize_json(item))
    return out
