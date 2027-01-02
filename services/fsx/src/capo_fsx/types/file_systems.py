"""Generated from Smithy shape ``com.amazonaws.fsx#FileSystems``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.file_system

FileSystems: TypeAlias = list["capo_fsx.types.file_system.FileSystem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FileSystems:
    import capo_fsx.types.file_system

    out: FileSystems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.file_system._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: FileSystems) -> list[Any]:
    import capo_fsx.types.file_system

    return [capo_fsx.types.file_system._redact_sensitive(item) for item in value]
