"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingProjectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_projection

SizingProjectionList: TypeAlias = list[
    "capo_backup_external.types.sizing_projection.SizingProjection"
]


# --- restJson1 ser/de ---
def serialize_json(value: SizingProjectionList) -> list:
    import capo_backup_external.types.sizing_projection

    out: list = []
    for item in value:
        out.append(capo_backup_external.types.sizing_projection.serialize_json(item))
    return out


def deserialize_json(data: list) -> SizingProjectionList:
    import capo_backup_external.types.sizing_projection

    out: SizingProjectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup_external.types.sizing_projection.deserialize_json(item))
    return out
