"""Generated from Smithy shape ``com.amazonaws.s3files#FileSystems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3files.types.list_file_systems_description

FileSystems: TypeAlias = list[
    "capo_s3files.types.list_file_systems_description.ListFileSystemsDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FileSystems:
    import capo_s3files.types.list_file_systems_description

    out: FileSystems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_s3files.types.list_file_systems_description._deserialize_json(item)
        )
    return out
