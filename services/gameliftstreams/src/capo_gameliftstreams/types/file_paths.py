"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#FilePaths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.file_path

FilePaths: TypeAlias = list["capo_gameliftstreams.types.file_path.FilePath"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilePaths) -> list:
    return list(value)


def _deserialize_json(data: list) -> FilePaths:
    return [item for item in data if item is not None]
