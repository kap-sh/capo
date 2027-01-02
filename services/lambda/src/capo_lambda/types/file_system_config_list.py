"""Generated from Smithy shape ``com.amazonaws.lambda#FileSystemConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.file_system_config

FileSystemConfigList: TypeAlias = list[
    "capo_lambda.types.file_system_config.FileSystemConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FileSystemConfigList) -> list:
    import capo_lambda.types.file_system_config

    out: list = []
    for item in value:
        out.append(capo_lambda.types.file_system_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FileSystemConfigList:
    import capo_lambda.types.file_system_config

    out: FileSystemConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.file_system_config._deserialize_json(item))
    return out
