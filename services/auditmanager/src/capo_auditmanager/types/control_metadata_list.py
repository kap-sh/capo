"""Generated from Smithy shape ``com.amazonaws.auditmanager#ControlMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.control_metadata

ControlMetadataList: TypeAlias = list[
    "capo_auditmanager.types.control_metadata.ControlMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlMetadataList:
    import capo_auditmanager.types.control_metadata

    out: ControlMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.control_metadata._deserialize_json(item))
    return out
