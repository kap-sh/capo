"""Generated from Smithy shape ``com.amazonaws.codebuild#ProjectFileSystemLocations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.project_file_system_location

ProjectFileSystemLocations: TypeAlias = list[
    "capo_codebuild.types.project_file_system_location.ProjectFileSystemLocation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProjectFileSystemLocations) -> list:
    import capo_codebuild.types.project_file_system_location

    out: list = []
    for item in value:
        out.append(
            capo_codebuild.types.project_file_system_location._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ProjectFileSystemLocations:
    import capo_codebuild.types.project_file_system_location

    out: ProjectFileSystemLocations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.project_file_system_location._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProjectFileSystemLocations) -> list:
    import capo_codebuild.types.project_file_system_location

    out: list = []
    for item in value:
        out.append(
            capo_codebuild.types.project_file_system_location._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> ProjectFileSystemLocations:
    import capo_codebuild.types.project_file_system_location

    out: ProjectFileSystemLocations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.project_file_system_location._deserialize_cbor(item)
        )
    return out
