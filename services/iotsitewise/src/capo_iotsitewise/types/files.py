"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Files``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.file

Files: TypeAlias = list["capo_iotsitewise.types.file.File"]


# --- restJson1 ser/de ---
def _serialize_json(value: Files) -> list:
    import capo_iotsitewise.types.file

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.file._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Files:
    import capo_iotsitewise.types.file

    out: Files = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.file._deserialize_json(item))
    return out
