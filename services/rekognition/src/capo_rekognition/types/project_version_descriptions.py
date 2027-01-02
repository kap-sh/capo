"""Generated from Smithy shape ``com.amazonaws.rekognition#ProjectVersionDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.project_version_description

ProjectVersionDescriptions: TypeAlias = list[
    "capo_rekognition.types.project_version_description.ProjectVersionDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProjectVersionDescriptions:
    import capo_rekognition.types.project_version_description

    out: ProjectVersionDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.project_version_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
