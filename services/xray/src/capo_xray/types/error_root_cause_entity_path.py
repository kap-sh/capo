"""Generated from Smithy shape ``com.amazonaws.xray#ErrorRootCauseEntityPath``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.error_root_cause_entity

ErrorRootCauseEntityPath: TypeAlias = list[
    "capo_xray.types.error_root_cause_entity.ErrorRootCauseEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorRootCauseEntityPath:
    import capo_xray.types.error_root_cause_entity

    out: ErrorRootCauseEntityPath = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.error_root_cause_entity._deserialize_json(item))
    return out
