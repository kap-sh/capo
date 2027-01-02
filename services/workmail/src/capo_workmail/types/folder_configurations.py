"""Generated from Smithy shape ``com.amazonaws.workmail#FolderConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.folder_configuration

FolderConfigurations: TypeAlias = list[
    "capo_workmail.types.folder_configuration.FolderConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FolderConfigurations) -> list:
    import capo_workmail.types.folder_configuration

    out: list = []
    for item in value:
        out.append(
            capo_workmail.types.folder_configuration._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> FolderConfigurations:
    import capo_workmail.types.folder_configuration

    out: FolderConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.folder_configuration._deserialize_aws_json_1_1(item)
        )
    return out
